import { useEffect, useState } from "react";
import Plot from "react-plotly.js";

const TopicModeling = () => {
  const [graphData, setGraphData] = useState(null);

  useEffect(() => {
    // Appel à l'API Flask pour récupérer les données du graphique
    const fetchGraphData = async () => {
      const response = await fetch("http://localhost:5000/get_sentiment_data");
      const data = await response.json();
      setGraphData(data.graph);
    };

    fetchGraphData();
  }, []);

  // Si les données sont encore en cours de récupération, afficher un message de chargement
  if (!graphData) {
    return <div>Loading...</div>;
  }

  // Rendre la figure
  return (
    <div>
      <h2>Sentiments over time</h2>
      <Plot
        data={JSON.parse(graphData).data} // Utiliser le JSON pour la donnée
        layout={JSON.parse(graphData).layout} // Utiliser le JSON pour le layout
      />
    </div>
  );
};

export default TopicModeling;
