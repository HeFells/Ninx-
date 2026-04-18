export function ModelCard({ name, framework }: { name: string; framework: string }) {
  return (
    <article className="card">
      <h3>{name}</h3>
      <p>Framework: {framework}</p>
    </article>
  )
}
