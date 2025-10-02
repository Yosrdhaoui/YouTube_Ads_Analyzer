import { useEffect, useState } from "react";
import "./topicModelingTable.css";
const TopicModeling = ({ topic }) => {
  //   const topicModelingData = JSON.stringify(topic);
  console.log(topic);
  return (
    <div className="topic-modeling-container">
      <h2 className="table-title">Topic Modeling Results</h2>
      <table className="topic-modeling-table">
        <thead>
          <tr>
            <th>Topic</th>
            <th>Negative Count</th>
            <th>Positive Count</th>
            <th>Total Sentiment</th>
          </tr>
        </thead>
        <tbody>
          {topic?.map((item, index) => (
            <tr
              key={index}
              className={`topic-row ${item.negative_count > item.positive_count ? "negative-dominant" : "positive-dominant"}`}
            >
              <td>{item.topic}</td>
              <td className="negative-count">{item.negative_count}</td>
              <td className="positive-count">{item.positive_count}</td>
              <td className="sentiment-bar">
                <div
                  className="sentiment-indicator"
                  style={{
                    width: "100%",
                    display: "flex",
                    backgroundColor: "#f0f0f0",
                    borderRadius: "5px",
                    overflow: "hidden",
                  }}
                >
                  <div
                    style={{
                      width: `${(item.negative_count / (item.negative_count + item.positive_count)) * 100}%`,
                      backgroundColor: "rgba(255, 99, 132, 0.6)",
                      height: "20px",
                    }}
                  />
                  <div
                    style={{
                      width: `${(item.positive_count / (item.negative_count + item.positive_count)) * 100}%`,
                      backgroundColor: "rgba(75, 192, 192, 0.6)",
                      height: "20px",
                    }}
                  />
                </div>
              </td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
};

export default TopicModeling;
