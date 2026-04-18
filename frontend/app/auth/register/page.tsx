export default function RegisterPage() {
  return (
    <section className="card">
      <h1>Registro</h1>
      <form>
        <input placeholder="Username" />
        <input placeholder="Email" />
        <input placeholder="Password" type="password" />
        <button type="submit">Criar conta</button>
      </form>
    </section>
  )
}
