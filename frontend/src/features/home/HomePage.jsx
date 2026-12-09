import vinyl from "../../assets/vinyl.png";

export default function HomePage() {
  return (
    <section className="home">
      <h1>Sunday Spins</h1>
      <img src={vinyl} alt="" width="144" height="144" />
    </section>
  );
}