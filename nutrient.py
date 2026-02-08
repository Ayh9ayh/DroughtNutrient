def nutrient_score(ndvi):
    return abs(ndvi.mean() - 0.5)

