torch.save(model.state_dict(), OUT / "digits_mlp.pt")
joblib.dump(scaler, OUT / "digits_scaler.joblib")
