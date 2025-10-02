"use client";

import CardDataStats from "@/components/CardDataStats";
import ChartOne from "@/components/Charts/ChartOne";
import ChartThree from "@/components/Charts/ChartThree";
import EngagementChart from "@/components/Charts/EngagementChart";
import SentimentChart from "@/components/SentimentChart";
import TopicModeling from "@/components/TopicModeling";
import Image from "next/image";
import { useEffect, useState } from "react";

const Dashboard: React.FC = () => {
  const [data, setData] = useState(null);

  useEffect(() => {
    const storedData = localStorage.getItem("dashboardData");
    console.log("storedData", storedData);
    if (storedData) {
      setData(JSON.parse(storedData));
    }
  }, []);

  return (
    <div>
      {data && (
        <div className="grid grid-cols-1 gap-4 md:grid-cols-2 md:gap-6 xl:grid-cols-4 2xl:gap-7.5">
          <CardDataStats
            title="Total views"
            total={data.video_infos.views ?? 0}
          >
            <Image src="/images/view.png" alt={""} width={24} height={24} />
          </CardDataStats>
          <CardDataStats
            title="Total likes"
            total={data.video_infos.likes ?? 0}
          >
            <Image src="/images/like.png" alt={""} width={24} height={24} />
          </CardDataStats>
          <CardDataStats
            title="Total Comments"
            total={data.video_infos.nbComments ?? 0}
          >
            <Image
              src="/images/comment-2.png"
              alt={""}
              width={24}
              height={24}
            />
          </CardDataStats>
          <CardDataStats
            title="Favorites"
            total={data.video_infos.favorites ?? 0}
          >
            <Image src="/images/favorite.png" alt={""} width={24} height={24} />
          </CardDataStats>
        </div>
      )}
      {/* <EngagementChart videoData={data} /> */}
      <div className="mt-4 grid grid-cols-12 gap-4 md:mt-6 md:gap-6 2xl:mt-7.5 2xl:gap-7.5">
        <SentimentChart data={data?.sentiment_trends} />
        <TopicModeling topic={data?.topic_modeling_result} />
      </div>
    </div>
  );
};
export default Dashboard;
