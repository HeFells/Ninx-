import './globals.css'
import Link from 'next/link'

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="en">
      <body>
        <header className="nav">
          <Link href="/">Ninx Hub</Link>
          <nav>
            <Link href="/models">Model Hub</Link>
            <Link href="/datasets">Datasets</Link>
            <Link href="/spaces">Spaces</Link>
            <Link href="/auth/login">Login</Link>
          </nav>
        </header>
        <main>{children}</main>
      </body>
    </html>
  )
}
