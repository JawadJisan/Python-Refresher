import Sidebar from "@/components/Sidebar";
import { getModules } from "@/lib/content";

export default function CourseLayout({ children }: { children: React.ReactNode }) {
  return (
    <div className="mx-auto max-w-[90rem] px-4 pt-8 sm:px-6 lg:flex lg:gap-10">
      <Sidebar modules={getModules()} />
      <div className="min-w-0 flex-1">{children}</div>
    </div>
  );
}
