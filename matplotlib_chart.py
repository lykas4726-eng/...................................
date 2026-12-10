import matplotlib

matplotlib.use("Agg")  # без вікна, лише малювання в пам'яті
import matplotlib.pyplot as plt


def make_chart(values):
    fig, ax = plt.subplots()
    ax.plot(values, marker="o")
    ax.set_title("Графік оцінок")
    fig.canvas.draw()
    size = fig.canvas.get_width_height()
    plt.close(fig)
    return size
