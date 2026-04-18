import { Hero } from '../components/hero'

export default function HomePage() {
  return (
    <>
      <Hero />
      <section className="grid">
        <div className="card"><h2>Model Hub</h2><p>Publique checkpoints e endpoints.</p></div>
        <div className="card"><h2>Datasets</h2><p>Compartilhe conjuntos de dados versionados.</p></div>
        <div className="card"><h2>Spaces</h2><p>Hospede demos em Gradio/Streamlit.</p></div>
      </section>
    </>
  )
}
