export const metadata = {
  title: 'ShipOS — The Operating System for AI-Powered Output',
  description: 'Transform from AI-curious to AI-shipping. The membership platform for builders who want to deploy agents, not just read about them.',
}

export default function RootLayout({
  children,
}: {
  children: React.ReactNode
}) {
  return (
    <html lang="en">
      <body className="bg-gray-950 text-gray-100">{children}</body>
    </html>
  )
}