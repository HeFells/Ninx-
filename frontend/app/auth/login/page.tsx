export default function LoginPage() {
  return (
    <section className="card">
      <h1>Login</h1>
      <form>
        <input placeholder="Email" />
        <input placeholder="Password" type="password" />
        <button type="submit">Entrar</button>
      </form>
    </section>
  )
}
