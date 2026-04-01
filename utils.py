import matplotlib.pyplot as plt

def plot_gel(fragments, distances):
    fig, ax = plt.subplots(figsize=(4, 6))

    ax.set_title("Gel Electrophoresis Result")
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 100)

    for i, d in enumerate(distances):
        ax.hlines(y=d, xmin=2, xmax=8)
        ax.text(8.5, d, f"{fragments[i]} bp", fontsize=8)

    ax.invert_yaxis()
    ax.set_xlabel("Lane")
    ax.set_ylabel("Migration Distance")

    return fig