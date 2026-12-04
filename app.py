mileage = st.number_input(
    "Mileage (km/l)",
    min_value=1.0,
    max_value=50.0,
    value=18.0
)

# Prediction button
if st.button("Predict Car Price"):

    input_data = pd.DataFrame({
        'Car_Age': [car_age],
        'Kilometers_Driven': [kilometers],
        'Mileage': [mileage]
    })

    prediction = model.predict(input_data)

    st.success(
        f"Estimated Car Price: ₹{prediction[0]:.2f} Lakhs"
    )
