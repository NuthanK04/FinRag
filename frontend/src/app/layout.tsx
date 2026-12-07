import type { Metadata } from "next";
import { Geist, Geist_Mono } from "next/font/google";
import { ThemeProvider } from "@/components/providers/theme-provider";
import { QueryProvider } from "@/components/providers/query-provider";
import "./globals.css";

const geistSans = Geist({
  variable: "--font-geist-sans",
  subsets: ["latin"],
});

const geistMono = Geist_Mono({
  variable: "--font-geist-mono",
  subsets: ["latin"],
});

export const metadata: Metadata = {
  title: {
    default: "FinRAG | AI Financial Intelligence",
    template: "%s | FinRAG",
  },
  description: "Research annual reports, compare companies, analyze financial metrics and explore evidence-based insights with agentic AI.",
  applicationName: "FinRAG",
  authors: [{ name: "Nuthan K", url: "https://nuthan.in" }],
  creator: "Nuthan K",
  keywords: [
    "Financial Intelligence",
    "Agentic AI",
    "RAG",
    "Financial Research",
    "Company Analysis",
    "LangGraph",
    "MCP",
  ],
  openGraph: {
    title: "FinRAG | AI Financial Intelligence",
    description: "Evidence-based financial research powered by agentic AI.",
    type: "website",
    siteName: "FinRAG",
  },
};

export default function RootLayout({
  children,
}: Readonly<{
  children: React.ReactNode;
}>) {
  return (
    <html
      lang="en"
      suppressHydrationWarning
      className={`${geistSans.variable} ${geistMono.variable} h-full antialiased`}
    >
      <body className="min-h-full flex flex-col">
        <ThemeProvider
          attribute="class"
          defaultTheme="system"
          enableSystem
          disableTransitionOnChange
          storageKey="finrag-theme"
        >
          <QueryProvider>{children}</QueryProvider>
        </ThemeProvider>
      </body>
    </html>
  );
}
