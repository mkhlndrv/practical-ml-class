def save_fare_histogram(df, path):
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    figure, axes = plt.subplots()
    df["fare_amount"].hist(bins=50, ax=axes)
    axes.set_title("fares")
    figure.savefig(path)
    plt.close(figure)
