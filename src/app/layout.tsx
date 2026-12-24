import type { Metadata, Viewport } from 'next';
import { Inter, Montserrat } from 'next/font/google';
import './globals.css';

const inter = Inter({
  subsets: ['latin'],
  variable: '--font-inter',
  display: 'swap',
});

const montserrat = Montserrat({
  subsets: ['latin'],
  weight: ['600', '700', '800'],
  variable: '--font-montserrat',
  display: 'swap',
});

export const metadata: Metadata = {
  title: 'CFA Quest • Duolingo CFA Level 1 & Studio Insta',
  description:
    'Révise le CFA Level 1 (cours HEC Montréal) façon Duolingo et génère tes scripts Reels & Carrousels Instagram.',
  manifest: '/cfa-quest/manifest.json',
  appleWebApp: {
    capable: true,
    statusBarStyle: 'black-translucent',
    title: 'CFA Quest',
  },
  icons: {
    icon: '/cfa-quest/icon.svg',
    apple: '/cfa-quest/icon.svg',
  },
};

export const viewport: Viewport = {
  themeColor: '#0D1117',
  width: 'device-width',
  initialScale: 1,
  maximumScale: 1,
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="fr" className={`${inter.variable} ${montserrat.variable}`}>
      <body className="min-h-screen bg-finance-bg font-sans text-finance-text selection:bg-finance-emerald/30">
        {children}
      </body>
    </html>
  );
}
