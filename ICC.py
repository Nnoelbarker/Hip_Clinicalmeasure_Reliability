import pandas as pd
import pingouin as pg
import numpy as np


df = pd.read_excel(r"C:\Users\mbznn\Documents\Hip_publication\Full_Dataset.xlsx")

measures = ["NS", "ER", "IR"]

#fUNCTION icc
def calculate_icc(df, col1, col2):
    temp = df[["Participant", col1, col2]].melt(id_vars=["Participant"], var_name="rater", value_name="score")
    icc = pg.intraclass_corr(data=temp, targets="Participant", raters="rater", ratings="score")
    icc_val = icc[icc["Type"] == "ICC2"]["ICC"].values[0]
    return icc_val

#SEM MDC Function
def sem_mdc(sd, icc):
    sem = sd * np.sqrt(1 - icc)
    mdc = sem * 1.96 * np.sqrt(2)
    return sem, mdc

# ICC, SEM, MDC results
icc_results = []
for m in measures:
    #Intra-rater M1 vs M3
    intra_icc = calculate_icc(df, f"{m}_M1", f"{m}_M3")
    sd_intra = df[[f"{m}_M1", f"{m}_M3"]].stack().std()
    sem_intra, mdc_intra = sem_mdc(sd_intra, intra_icc)

    #Inter-rater M1 vs M2
    inter_icc = calculate_icc(df, f"{m}_M1", f"{m}_M2")
    sd_inter = df[[f"{m}_M1", f"{m}_M2"]].stack().std()
    sem_inter, mdc_inter = sem_mdc(sd_inter, inter_icc)

    icc_results.append({
        "Measure": m,
        "Intra_rater_ICC": intra_icc,
        "Intra_SEM": sem_intra,
        "Intra_MDC": mdc_intra,
        "Inter_rater_ICC": inter_icc,
        "Inter_SEM": sem_inter,
        "Inter_MDC": mdc_inter
    })

icc_df = pd.DataFrame(icc_results)

#LvsR
diff_results = []
for pid, sub in df.groupby("Participant"):
    row = {
        "Participant": pid,
        "Sex": sub['Sex'].values[0],
        "Age": sub['Age'].values[0],
        "Height": sub['Height'].values[0],
        "Weight": sub['Weight'].values[0],
        "BMI": sub['BMI'].values[0]
    }
    for m in measures:
        left_vals = sub.loc[sub["Leg"] == "L", [f"{m}_M1", f"{m}_M2", f"{m}_M3"]]
        right_vals = sub.loc[sub["Leg"] == "R", [f"{m}_M1", f"{m}_M2", f"{m}_M3"]]
        left_mean = left_vals.mean(axis=1).mean()
        right_mean = right_vals.mean(axis=1).mean()
        row[f"{m}_diff_LR"] = left_mean - right_mean
        row[f"{m}_mean"] = left_vals.append(right_vals).mean().mean()
        row[f"{m}_sd"] = left_vals.append(right_vals).stack().std()
    diff_results.append(row)

diff_df = pd.DataFrame(diff_results)

#excelsave
output_path = r"C:\Users\mbznn\Documents\Hip_publication\analysis_results.xlsx"
with pd.ExcelWriter(output_path) as writer:
    icc_df.to_excel(writer, sheet_name="ICC_SEM_MDC", index=False)
    diff_df.to_excel(writer, sheet_name="Leg_Differences", index=False)

print(f"Results saved to {output_path}")
