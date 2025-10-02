"use client";

import { Input } from "@nextui-org/input";
import { useRouter } from "next/navigation";
import { useState } from "react";
import { FaArrowRight, FaSpinner } from "react-icons/fa";
import { motion } from "framer-motion";
import Image from "next/image";
import "./welcome.css";

const Welcome: React.FC = () => {
  const router = useRouter();
  const [url, setUrl] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const upload = async () => {
    if (!url.trim()) {
      setError("Please enter a valid URL");
      return;
    }

    setLoading(true);
    setError("");

    try {
      const response = await fetch("http://127.0.0.1:5000/api/dashboard", {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
        },
        body: JSON.stringify({ url }),
      });
      console.log("response", response);
      if (!response.ok) {
        throw new Error("Failed to fetch dashboard data");
      }

      const result = await response.json();
      console.log(result);

      localStorage.setItem("dashboardData", JSON.stringify(result));
      router.push("/Dashboard");
    } catch (err) {
      setError(
        err instanceof Error ? err.message : "An unexpected error occurred",
      );
      setLoading(false);
    }
  };

  return (
    <div className="relative flex min-h-screen items-center justify-center overflow-hidden">
      {/* Background Image */}
      <div className="absolute inset-0 z-0">
        <Image
          src="/images/image1.png"
          alt="Background"
          layout="fill"
          objectFit="cover"
          quality={90}
          className="opacity-30"
        />
      </div>

      {/* Content Container */}
      <motion.div
        initial={{ opacity: 0, scale: 0.9 }}
        animate={{ opacity: 1, scale: 1 }}
        transition={{ duration: 0.5 }}
        className="relative z-10 w-full max-w-md rounded-xl bg-white/70 p-8 shadow-2xl backdrop-blur-sm"
      >
        <h1 className="mb-8 text-center text-4xl font-bold text-gray-800">
          Act' <span className="italic">Ad</span>
        </h1>
        <div className="">
          <div className="relative">
            <Input
              // isClearable
              type="text"
              variant="bordered"
              placeholder="Enter your ad URL"
              value={url}
              // onClear={() => setUrl("")}
              onChange={(e) => setUrl(e.target.value)}
              className="w-full"
              width="500px"
            />

            <motion.button
              onClick={upload}
              disabled={loading}
              whileHover={{ scale: 1.05 }}
              whileTap={{ scale: 0.95 }}
              className={`
              absolute right-0 top-0 mr-1 mt-1 rounded-full p-2 
              ${loading ? "cursor-not-allowed bg-gray-300" : "hover:bg-greendark1 bg-greendark text-white"}
              transition-colors duration-300 ease-in-out
            `}
            >
              {loading ? (
                <FaSpinner className="animate-spin" />
              ) : (
                <FaArrowRight />
              )}
            </motion.button>
          </div>
        </div>
        {error && (
          <motion.div
            initial={{ opacity: 0, y: -10 }}
            animate={{ opacity: 1, y: 0 }}
            className="mt-2 text-center text-sm text-red-500"
          >
            {error}
          </motion.div>
        )}

        {loading && (
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            className="mt-4 text-center text-gray-600"
          >
            <p>Analyzing your ad...</p>
          </motion.div>
        )}
      </motion.div>
    </div>
  );
};

export default Welcome;
