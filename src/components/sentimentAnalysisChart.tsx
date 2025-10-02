import React, { useState, useEffect } from "react";
import {
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  Legend,
  PieChart,
  Pie,
  Cell,
  LineChart,
  Line,
  ResponsiveContainer,
} from "recharts";
import axios from "axios";

const SentimentAnalysisVisualizations = () => {
  const [sentimentData, setSentimentData] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState(null);

  useEffect(() => {
    const fetchSentimentData = async () => {
      try {
        // Replace with your actual backend endpoint
        const response = await axios.get(
          "http://localhost:5000/get_sentiment_analysis",
        );
        setSentimentData(response.data);
        setLoading(false);
      } catch (err) {
        setError("Failed to fetch sentiment data");
        setLoading(false);
      }
    };

    fetchSentimentData();
  }, []);

  if (loading) return <div>Loading...</div>;
  if (error) return <div>{error}</div>;
  if (!sentimentData) return <div>No data available</div>;

  // Prepare data for different visualizations
  const sentimentSummary = {
    positive: sentimentData.filter((item) => item.sentiment === "Positive")
      .length,
    negative: sentimentData.filter((item) => item.sentiment === "Negative")
      .length,
  };

  // Sentiment Distribution Pie Chart
  const pieData = [
    { name: "Positive", value: sentimentSummary.positive },
    { name: "Negative", value: sentimentSummary.negative },
  ];

  const COLORS = ["#00C49F", "#FF6384"];

  // Sentiment Scores Bar Chart
  const scoreBarData = sentimentData.map((item, index) => ({
    name: `Comment ${index + 1}`,
    positiveScore: item.positive_score,
    negativeScore: item.negative_score,
  }));

  // Time-based Sentiment Trend (if datetime is available)
  const sentimentOverTime = sentimentData.reduce((acc, item) => {
    const date = item.date.split("T")[0]; // Assuming ISO date format
    if (!acc[date]) {
      acc[date] = {
        date,
        positiveComments: 0,
        negativeComments: 0,
      };
    }

    if (item.sentiment === "Positive") {
      acc[date].positiveComments++;
    } else {
      acc[date].negativeComments++;
    }

    return acc;
  }, {});

  const sentimentTrendData = Object.values(sentimentOverTime);

  return (
    <div className="space-y-8 p-4">
      <h1 className="mb-4 text-2xl font-bold">
        Sentiment Analysis Visualizations
      </h1>

      {/* Sentiment Distribution Pie Chart */}
      <div className="rounded-lg bg-white p-4 shadow-md">
        <h2 className="mb-4 text-xl font-semibold">Sentiment Distribution</h2>
        <ResponsiveContainer width="100%" height={300}>
          <PieChart>
            <Pie
              data={pieData}
              cx="50%"
              cy="50%"
              labelLine={false}
              outerRadius={80}
              fill="#8884d8"
              dataKey="value"
              label={({ name, percent }) =>
                `${name} ${(percent * 100).toFixed(0)}%`
              }
            >
              {pieData.map((entry, index) => (
                <Cell
                  key={`cell-${index}`}
                  fill={COLORS[index % COLORS.length]}
                />
              ))}
            </Pie>
            <Tooltip />
            <Legend />
          </PieChart>
        </ResponsiveContainer>
      </div>

      {/* Sentiment Scores Bar Chart */}
      <div className="rounded-lg bg-white p-4 shadow-md">
        <h2 className="mb-4 text-xl font-semibold">Sentiment Scores</h2>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={scoreBarData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="name" />
            <YAxis />
            <Tooltip />
            <Legend />
            <Bar dataKey="positiveScore" fill="#00C49F" name="Positive Score" />
            <Bar dataKey="negativeScore" fill="#FF6384" name="Negative Score" />
          </BarChart>
        </ResponsiveContainer>
      </div>

      {/* Sentiment Trend Over Time */}
      <div className="rounded-lg bg-white p-4 shadow-md">
        <h2 className="mb-4 text-xl font-semibold">Sentiment Trend</h2>
        <ResponsiveContainer width="100%" height={300}>
          <LineChart data={sentimentTrendData}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="date" />
            <YAxis />
            <Tooltip />
            <Legend />
            <Line
              type="monotone"
              dataKey="positiveComments"
              stroke="#00C49F"
              name="Positive Comments"
            />
            <Line
              type="monotone"
              dataKey="negativeComments"
              stroke="#FF6384"
              name="Negative Comments"
            />
          </LineChart>
        </ResponsiveContainer>
      </div>

      {/* Raw Data Table */}
      <div className="rounded-lg bg-white p-4 shadow-md">
        <h2 className="mb-4 text-xl font-semibold">Sentiment Details</h2>
        <div className="overflow-x-auto">
          <table className="w-full border-collapse">
            <thead>
              <tr className="bg-gray-200">
                <th className="border p-2">Comment</th>
                <th className="border p-2">Sentiment</th>
                <th className="border p-2">Positive Score</th>
                <th className="border p-2">Negative Score</th>
              </tr>
            </thead>
            <tbody>
              {sentimentData.map((item, index) => (
                <tr key={index} className="hover:bg-gray-100">
                  <td className="max-w-xs truncate border p-2">
                    {item.comment}
                  </td>
                  <td className="border p-2">{item.sentiment}</td>
                  <td className="border p-2">
                    {item.positive_score.toFixed(4)}
                  </td>
                  <td className="border p-2">
                    {item.negative_score.toFixed(4)}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  );
};

export default SentimentAnalysisVisualizations;
