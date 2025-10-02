import {
  Chart,
  CategoryScale, // Import the 'category' scale
  LinearScale, // For numerical data
  BarElement, // For bar charts
  Title,
  Tooltip,
  Legend,
} from "chart.js";

// Register the components
Chart.register(CategoryScale, LinearScale, BarElement, Title, Tooltip, Legend);

import { Bar } from "react-chartjs-2";

const SentimentChart = ({ data }) => {
  const chartData = {
    labels: data?.map((item) => `Week ${item.week}`),
    datasets: [
      {
        label: "Positive",
        data: data?.map((item) => item.positive),
        backgroundColor: "rgba(75, 192, 192, 0.6)",
      },
      // {
      //   label: "Neutral",
      //   data: data?.map((item) => item.neutral),
      //   backgroundColor: "rgba(255, 206, 86, 0.6)",
      // },
      {
        label: "Negative",
        data: data?.map((item) => item.negative),
        backgroundColor: "rgba(255, 99, 132, 0.6)",
      },
    ],
  };

  const options = {
    responsive: true,
    plugins: {
      title: {
        display: true,
        text: "Sentiment Analysis Over Time",
      },
      tooltip: {
        callbacks: {
          label: function (tooltipItem) {
            return `${tooltipItem.dataset.label}: ${tooltipItem.raw}`;
          },
        },
      },
    },
    scales: {
      y: {
        beginAtZero: true, // Start the y-axis from zero
        max:
          Math.max(
            ...(data?.map((item) =>
              Math.max(
                item?.positive ?? 0,
                item?.neutral ?? 0,
                item?.negative ?? 0,
              ),
            ) ?? []),
          ) * 1.1, // Dynamically set the max value slightly higher than the highest value
        ticks: {
          stepSize: 1, // Adjust step size (default is usually auto)
        },
      },
    },
  };

  return (
    <div className="col-span-12 rounded-sm border border-stroke bg-white px-5 pb-5 pt-7.5 shadow-default dark:border-strokedark dark:bg-boxdark sm:px-7.5 xl:col-span-8">
      <Bar data={chartData} options={options} />
    </div>
  );
};

export default SentimentChart;
