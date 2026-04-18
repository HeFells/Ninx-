const spaces = [
  { name: 'Chat Demo', stack: 'Gradio + FastAPI' },
  { name: 'Vision Playground', stack: 'Streamlit + Torch' }
]

export default function SpacesPage() {
  return (
    <section>
      <h1>Spaces</h1>
      <div className="grid">
        {spaces.map((space) => (
          <article key={space.name} className="card">
            <h3>{space.name}</h3>
            <p>{space.stack}</p>
          </article>
        ))}
      </div>
    </section>
  )
}
