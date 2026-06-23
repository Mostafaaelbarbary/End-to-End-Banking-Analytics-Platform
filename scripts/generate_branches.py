import pandas as pd

branches = [
    [1, "Cairo Downtown Branch", "Cairo", "Greater Cairo"],
    [2, "Nasr City Branch", "Cairo", "Greater Cairo"],
    [3, "New Cairo Branch", "Cairo", "Greater Cairo"],
    [4, "Giza Main Branch", "Giza", "Greater Cairo"],
    [5, "Alexandria Central Branch", "Alexandria", "North Coast"],
    [6, "Mansoura Branch", "Mansoura", "Delta"],
    [7, "Tanta Branch", "Tanta", "Delta"],
    [8, "Assiut Branch", "Assiut", "Upper Egypt"],
    [9, "Ismailia Branch", "Ismailia", "Canal"],
    [10, "Hurghada Branch", "Hurghada", "Red Sea"]
]

df_branches = pd.DataFrame(
    branches,
    columns=["BranchID", "BranchName", "City", "Region"]
)

df_branches.to_csv("branches.csv", index=False)

print(df_branches)
print("\nBranches Generated Successfully!")