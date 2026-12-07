"""Create two visualisations for the password model."""

import matplotlib.pyplot as plt

from password_model import length_results


def main():
    results = length_results()
    lengths = [result["length"] for result in results]
    counts = [result["password_count"] for result in results]
    probabilities = [
        result["single_probability"] for result in results
    ]

    figure, (count_axis, probability_axis) = plt.subplots(
        1, 2, figsize=(12, 5)
    )

    count_axis.plot(lengths, counts, marker="o")
    count_axis.set_title("Valid password space by length")
    count_axis.set_xlabel("Password length (characters)")
    count_axis.set_ylabel("Number of valid passwords")
    count_axis.ticklabel_format(axis="y", style="sci", scilimits=(0, 0))
    count_axis.grid(True)

    probability_axis.plot(lengths, probabilities, marker="o", color="darkorange")
    probability_axis.set_title("Single-attempt success probability")
    probability_axis.set_xlabel("Password length (characters)")
    probability_axis.set_ylabel("Probability")
    probability_axis.set_yscale("log")
    probability_axis.grid(True)

    figure.suptitle("Password length analysis")
    figure.tight_layout()
    plt.show()


if __name__ == "__main__":
    main()
