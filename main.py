from fastapi import FastAPI
app=FastAPI(
    title="Pincode lookup API",
    description="Auto Fill city and state from pincode  during checkout"
)



@app.get("/")
def root():
    return {"message":"Pincode lookup api"}
