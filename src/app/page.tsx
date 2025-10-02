import { Metadata } from "next";
import DefaultLayout from "@/components/Layouts/DefaultLayout";
import Welcome from "@/components/Welcome/Welcome";

export const metadata: Metadata = {
  title: "Act' Ad",
  description: "The customer's nag that matters",
};

export default function Home() {
  return (
    <>
      <DefaultLayout>
        {/* <ECommerce /> */}
        <Welcome />
      </DefaultLayout>
    </>
  );
}
