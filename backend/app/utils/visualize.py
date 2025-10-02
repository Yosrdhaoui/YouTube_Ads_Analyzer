from wordcloud import WordCloud
import matplotlib.pyplot as plt
import numpy as np

# Generate WordCloud for negative sentiment comments
def generate_negative_wordcloud(data):
    all_negative_text = " ".join(
        comment['text'] for comment in data['comments'] if comment['sentiment_type'] == 'negative'
    )
    wordcloud = WordCloud(width=800, height=400, background_color="white").generate(all_negative_text)
    plt.figure(figsize=(10, 6))
    plt.imshow(wordcloud, interpolation="bilinear")
    plt.axis("off")
    plt.title("WordCloud of Negative Sentiment Comments", fontsize=16)
    plt.tight_layout()
    plt.show()

# Visualize keywords for the most negative week
def visualize_keywords_for_week(keywords, week):
    LABELS = list(keywords.keys())
    VALUES = list(keywords.values())
    ANGLES = np.linspace(0, 2 * np.pi, len(LABELS), endpoint=False)
    WIDTH = 2 * np.pi / len(LABELS)
    OFFSET = np.pi / 2

    fig, ax = plt.subplots(figsize=(10, 10), subplot_kw={"projection": "polar"})
    ax.set_theta_offset(OFFSET)
    ax.set_ylim(0, max(VALUES) * 1.2)
    ax.set_frame_on(False)
    ax.xaxis.grid(False)
    ax.yaxis.grid(False)
    ax.set_xticks([])
    ax.set_yticks([])

    colors = plt.cm.viridis(np.linspace(0, 1, len(VALUES)))
    bars = ax.bar(ANGLES, VALUES, width=WIDTH, linewidth=2, color=colors, edgecolor="white")

    for angle, value, label in zip(ANGLES, VALUES, LABELS):
        ax.text(angle, value + 0.5, label, ha='center', va='center', fontsize=10, color="black")

    ax.set_title(f"Top Negative Keywords for Week {week}", va='bottom', fontsize=16)
    plt.show()

# Function to identify most liked comments