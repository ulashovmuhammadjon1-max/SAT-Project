import type { Metadata } from "next";
import { Source_Sans_3, Newsreader } from "next/font/google";
import { Analytics } from "@vercel/analytics/next";
import { Providers } from "@/components/shared/providers";
import { PALETTE_BOOT_SCRIPT } from "@/lib/appearance";
import "./globals.css";
import "katex/dist/katex.min.css";

const sans = Source_Sans_3({
  subsets: ["latin"],
  variable: "--font-sans",
  display: "swap",
});

const serif = Newsreader({
  subsets: ["latin"],
  variable: "--font-serif",
  display: "swap",
  style: ["normal", "italic"],
  adjustFontFallback: false,
});



export const metadata: Metadata = {
  title: {
    default: "Scholarly — Research, Mentorship & Learning",
    template: "%s | Scholarly",
  },
  description:
    "A free academic community for students: a research programme with mentors, AP courses, IELTS preparation, financial literacy, and SAT practice — all in one place.",
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en" suppressHydrationWarning>
      <head>
        {/* Applies the saved appearance palette before first paint. */}
        <script dangerouslySetInnerHTML={{ __html: PALETTE_BOOT_SCRIPT }} />
      </head>
      <body className={`${sans.variable} ${serif.variable} font-sans`}>
        <Providers>{children}</Providers>
        {/* Vercel Web Analytics: anonymous page views, referrers and countries,
            no cookies. Only reports on Vercel deployments; inert locally. */}
        <Analytics />
      </body>
    </html>
  );
}
