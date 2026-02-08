import numpy as np
import cv2
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap


def calculate_ndvi(rgb_img, nir_img):
    """
    Calculate NDVI with automatic resizing
    """
    # Extract red channel
    red = rgb_img[:, :, 0].astype(float)

    # Resize NIR to match RGB
    nir_resized = cv2.resize(
        nir_img,
        (red.shape[1], red.shape[0]),
        interpolation=cv2.INTER_LINEAR
    ).astype(float)

    ndvi = (nir_resized - red) / (nir_resized + red + 1e-6)
    return ndvi


def ndvi_heatmap(ndvi):
    fig, ax = plt.subplots()
    im = ax.imshow(ndvi, cmap="RdYlGn", vmin=-1, vmax=1)
    plt.colorbar(im, ax=ax, label="NDVI")
    ax.set_title("NDVI Heatmap")
    ax.axis("off")
    return fig


def ndvi_stress_map(ndvi):
    stress_map = np.zeros_like(ndvi)

    stress_map[ndvi < 0.1] = 0
    stress_map[(ndvi >= 0.1) & (ndvi < 0.3)] = 1
    stress_map[(ndvi >= 0.3) & (ndvi < 0.5)] = 2
    stress_map[ndvi >= 0.5] = 3

    cmap = ListedColormap([
        "#8B0000",  # barren
        "#FF4500",  # severe stress
        "#FFD700",  # moderate stress
        "#228B22"   # healthy
    ])

    labels = [
        "Barren / No vegetation",
        "Severely Stressed",
        "Moderately Stressed",
        "Healthy Vegetation"
    ]

    fig, ax = plt.subplots()
    im = ax.imshow(stress_map, cmap=cmap)
    ax.set_title("NDVI Stress Classification Map")
    ax.axis("off")

    cbar = plt.colorbar(im, ax=ax, ticks=[0.5, 1.5, 2.5, 3.5])
    cbar.ax.set_yticklabels(labels)

    return fig, stress_map
