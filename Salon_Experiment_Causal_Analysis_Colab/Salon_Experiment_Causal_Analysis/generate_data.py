import numpy as np
import pandas as pd
from pathlib import Path

rng = np.random.default_rng(20261129)
OUT = Path("data")
OUT.mkdir(exist_ok=True)

# Appointment-level synthetic A/B data: 22 outlets, approximately 300k rows.
n = 300_000
outlets = [f"OUT{i:02d}" for i in range(1, 23)]
regions = ["North", "South", "East", "West"]
outlet_region = {o: regions[(i // 6)] for i, o in enumerate(outlets)}
outlet = rng.choice(outlets, n)
region = np.array([outlet_region[o] for o in outlet])
client = rng.integers(1, 65001, n).astype(object)
walkin = rng.random(n) < 0.13
client[walkin] = None
treatment = rng.binomial(1, 0.5, n)
service_canonical = rng.choice(["Haircut", "Hair Colour", "Facial", "Spa", "Manicure"], n,
                               p=[.35,.18,.22,.15,.10])
variants = {
 "Haircut":["Hair Cut","Haircut","Men's Cut","Ladies Haircut"],
 "Hair Colour":["Hair Color","Hair Colour","Colouring","Global Color"],
 "Facial":["Facial","Face Clean Up","Skin Facial"],
 "Spa":["Spa","Body Spa","Massage"],
 "Manicure":["Manicure","Nail Care"]
}
service = [rng.choice(variants[s]) for s in service_canonical]
dates = pd.to_datetime("2026-01-01") + pd.to_timedelta(rng.integers(0, 180, n), unit="D")
# Booking outcome: explicit cancellations distinct from true no-shows.
p = rng.random(n)
status = np.where(p < .075, "no_show", np.where(p < .14, "cancelled", "completed"))
# modest initiative effects in synthetic data
status[(treatment == 1) & (status == "no_show") & (rng.random(n) < .12)] = "completed"
base = np.select([service_canonical=="Haircut",service_canonical=="Hair Colour",
                  service_canonical=="Facial",service_canonical=="Spa"],
                 [550,1800,1200,2200], default=700)
revenue = np.where(status=="completed", np.maximum(150, base*rng.lognormal(0,.22,n)), 0).round(2)
stylist = rng.choice([f"ST{i:03d}" for i in range(1,111)], n)
segment = rng.choice(["New","Returning","Loyal","At-risk"], n, p=[.28,.32,.25,.15])
pre_rev = np.maximum(0, rng.normal(1250, 550, n)).round(2)
df = pd.DataFrame({
 "appointment_id":[f"A{i:07d}" for i in range(n)], "client_id":client,
 "outlet_id":outlet, "region":region, "appointment_date":dates,
 "service_name":service, "stylist_id":stylist, "status":status,
 "revenue":revenue, "treatment":treatment, "pre_period_revenue":pre_rev,
 "customer_segment":segment
})
df.to_csv(OUT/"experiment_appointments.csv", index=False)

# Monthly regional panel with 12 pre months and 3 post months.
rows=[]
for reg in regions:
    treated = int(reg=="North")
    for m, date in enumerate(pd.date_range("2025-01-01","2026-03-01",freq="MS")):
        post = int(date >= pd.Timestamp("2026-01-01"))
        trend = m*1.4
        seasonal = 7*np.sin(2*np.pi*(date.month-1)/12)
        impact = treated*post*9
        visits = 820 + trend + seasonal + (18 if treated else 0) + impact + rng.normal(0,5)
        rows.append([reg,date,treated,post,visits])
pd.DataFrame(rows,columns=["region","month","treated_region","post","visits_per_1000_clients"]).to_csv(
    OUT/"historical_region_month.csv",index=False)
print("Synthetic data written to data/")
