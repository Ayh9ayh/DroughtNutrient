def classify_stress(ndvi_mean):
    if ndvi_mean < 0.4:
        return "Stressed"
    return "Healthy"
