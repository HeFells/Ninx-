import { api } from '../../lib/api'
import { ModelCard } from '../../components/model-card'

export default async function ModelsPage() {
  const response = await api.get('/models/')
  const models = response.data as { id: number; name: string; framework: string }[]

  return (
    <section>
      <h1>Model Hub</h1>
      <div className="grid">
        {models.map((model) => (
          <ModelCard key={model.id} name={model.name} framework={model.framework} />
        ))}
      </div>
    </section>
  )
}
