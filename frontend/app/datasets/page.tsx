import { api } from '../../lib/api'

export default async function DatasetsPage() {
  const response = await api.get('/datasets/')
  const datasets = response.data as { id: number; name: string; format: string }[]

  return (
    <section>
      <h1>Datasets</h1>
      <div className="grid">
        {datasets.map((dataset) => (
          <article key={dataset.id} className="card">
            <h3>{dataset.name}</h3>
            <p>Formato: {dataset.format}</p>
          </article>
        ))}
      </div>
    </section>
  )
}
