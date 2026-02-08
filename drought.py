def drought_score(ndvi):
    return abs(ndvi.mean() - 0.2)
