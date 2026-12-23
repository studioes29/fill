// Client IMAP minimal (TLS, LOGIN, UID SEARCH/FETCH/STORE) : imapflow se bloque au téléchargement sous Deno.
const enc = new TextEncoder(), dec = new TextDecoder();

export class Imap {
  #conn: Deno.TlsConn | null = null;
  #tampon = new Uint8Array(0);
  #n = 0;

  async connecter(hote: string, port = 993) {
    this.#conn = await Deno.connectTls({ hostname: hote, port });
    await this.#ligne(); // salutation du serveur
  }

  async #lire() {
    const morceau = new Uint8Array(64 * 1024);
    const n = await this.#conn!.read(morceau);
    if (n === null) throw new Error("IMAP : connexion fermée");
    const t = new Uint8Array(this.#tampon.length + n);
    t.set(this.#tampon); t.set(morceau.subarray(0, n), this.#tampon.length);
    this.#tampon = t;
  }

  async #ligne(): Promise<string> {
    for (;;) {
      const i = this.#tampon.indexOf(10);
      if (i >= 0) {
        const l = dec.decode(this.#tampon.subarray(0, i)).replace(/\r$/, "");
        this.#tampon = this.#tampon.slice(i + 1);
        return l;
      }
      await this.#lire();
    }
  }

  async #octets(n: number): Promise<Uint8Array> {
    while (this.#tampon.length < n) await this.#lire();
    const o = this.#tampon.slice(0, n);
    this.#tampon = this.#tampon.slice(n);
    return o;
  }

  // envoie une commande ; renvoie les lignes non étiquetées et les littéraux {n} reçus
  async commande(cmd: string): Promise<{ lignes: string[]; litteraux: Uint8Array[] }> {
    const tag = `A${++this.#n}`;
    await this.#conn!.write(enc.encode(`${tag} ${cmd}\r\n`));
    const lignes: string[] = [], litteraux: Uint8Array[] = [];
    for (;;) {
      const l = await this.#ligne();
      if (l.startsWith(tag + " ")) {
        if (!/^\S+ OK/i.test(l)) throw new Error(`IMAP ${cmd.split(" ")[0]} : ${l.slice(tag.length + 1, tag.length + 120)}`);
        return { lignes, litteraux };
      }
      lignes.push(l);
      const m = l.match(/\{(\d+)\}$/);
      if (m) litteraux.push(await this.#octets(Number(m[1])));
    }
  }

  static guillemets = (s: string) => `"${s.replace(/\\/g, "\\\\").replace(/"/g, '\\"')}"`;

  // lecture : la boîte est ouverte sans pouvoir rien y changer (aucun message marqué lu)
  async connexion(user: string, pass: string, lecture = false) {
    await this.commande(`LOGIN ${Imap.guillemets(user)} ${Imap.guillemets(pass)}`);
    await this.commande(lecture ? "EXAMINE INBOX" : "SELECT INBOX");
  }

  async chercher(criteres: string): Promise<number[]> {
    const { lignes } = await this.commande(`UID SEARCH ${criteres}`);
    const l = lignes.find((x) => /^\* SEARCH/i.test(x)) ?? "";
    return l.replace(/^\* SEARCH/i, "").trim().split(/\s+/).filter(Boolean).map(Number).filter(Number.isFinite);
  }

  // identifiant et poids d'un message, sans le télécharger
  async apercu(uid: number): Promise<{ id: string; poids: number }> {
    const { lignes, litteraux } = await this.commande(`UID FETCH ${uid} (RFC822.SIZE BODY.PEEK[HEADER.FIELDS (MESSAGE-ID)])`);
    const entete = litteraux[0] ? dec.decode(litteraux[0]) : "";
    return { id: (/<[^<>\s]+>/.exec(entete)?.[0] ?? "").slice(0, 400), poids: Number(/RFC822\.SIZE (\d+)/i.exec(lignes.join(" "))?.[1] ?? 0) };
  }

  nonLus(): Promise<number[]> { return this.chercher("UNSEEN"); }

  // source complète sans marquer le message lu
  async source(uid: number): Promise<Uint8Array | null> {
    const { litteraux } = await this.commande(`UID FETCH ${uid} BODY.PEEK[]`);
    return litteraux[0] ?? null;
  }

  async marquerLus(uids: number[]) {
    if (uids.length) await this.commande(`UID STORE ${uids.join(",")} +FLAGS.SILENT (\\Seen)`);
  }

  async fermer() {
    try { await this.commande("LOGOUT"); } catch { /* sans effet */ }
    try { this.#conn?.close(); } catch { /* déjà fermée */ }
  }
}
