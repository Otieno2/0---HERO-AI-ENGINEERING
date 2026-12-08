def audit(df: pd.DataFrame) -> None:
    print("shape:", df.shape)
    print("\ndtypes:\n", df.dtypes)
    print("\nmissing (count, %):")
    miss = df.isna().sum()
    for col in df.columns:
        print(f"  {col:<20} {miss[col]:>5}  {100 * miss[col] / len(df):>5.1f}%")
    print("\nduplicated rows:", int(df.duplicated().sum()))
    print("\nnumeric summary:\n", df.describe().T[["mean", "std", "min", "max"]])
    for col in df.select_dtypes(include="object").columns:
        print(f"\n{col} value counts:\n{df[col].value_counts(dropna=False)}")
