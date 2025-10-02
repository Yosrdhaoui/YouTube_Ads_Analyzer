import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


class SemiSupervisedTopicModeler:
    def __init__(self, comments, predefined_topics):
        """
        Initialize the semi-supervised topic modeling approach

        Parameters:
        - comments (list): List of text comments to categorize
        - predefined_topics (list): List of predefined topic descriptions
        """
        self.comments = comments
        self.predefined_topics = predefined_topics

        # Use a high-quality sentence embedding model
        self.embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

    def embed_text(self, texts):
        """
        Create embeddings for texts

        Parameters:
        - texts (list): List of texts to embed

        Returns:
        - numpy array of embeddings
        """
        return self.embedding_model.encode(texts, show_progress_bar=True)

    def calculate_topic_relevance(self):
        """
        Calculate relevance of each comment to predefined topics

        Returns:
        - DataFrame with topic relevance scores
        """
        # Embed comments and predefined topics
        comment_embeddings = self.embed_text(self.comments)
        topic_embeddings = self.embed_text(self.predefined_topics)

        # Calculate cosine similarity between comments and topics
        relevance_matrix = cosine_similarity(comment_embeddings, topic_embeddings)

        # Create DataFrame with relevance scores
        relevance_df = pd.DataFrame(
            relevance_matrix,
            columns=self.predefined_topics,
            index=range(len(self.comments)),
        )

        return relevance_df

    def categorize_comments(self, threshold=0.2):
        """
        Categorize comments based on topic relevance

        Parameters:
        - threshold (float): Minimum similarity score to assign a topic

        Returns:
        - List of topic assignments for each comment
        """
        relevance_df = self.calculate_topic_relevance()

        # Assign topics
        def assign_topic(row):
            # Find topics above threshold
            relevant_topics = row[row > threshold].index.tolist()

            # If no topics above threshold, return 'Uncategorized'
            if not relevant_topics:
                return "Uncategorized"

            # If multiple topics, return the most relevant
            return relevant_topics[row[relevant_topics].argmax()]

        # Apply topic assignment
        topics = relevance_df.apply(assign_topic, axis=1)

        return topics

    def detailed_topic_analysis(self):
        """
        Provide detailed analysis of topic distribution

        Returns:
        - Dictionary with topic statistics
        """
        topics = self.categorize_comments()

        analysis = {
            "topic_distribution": topics.value_counts(),
            "total_comments": len(topics),
            "categorized_comments": (topics != "Uncategorized").sum(),
            "uncategorized_percentage": (topics == "Uncategorized").mean() * 100,
        }

        return analysis
