import 'dotenv/config'
import fetch from 'node-fetch'
import { Client, GatewayIntentBits } from 'discord.js'

const token = process.env.DISCORD_BOT_TOKEN
const api = process.env.API_BASE_URL || 'http://localhost:8080'

const client = new Client({ intents: [GatewayIntentBits.Guilds, GatewayIntentBits.GuildMessages, GatewayIntentBits.MessageContent] })

client.on('messageCreate', async (m) => {
  if (!m.content.startsWith('!wen')) return
  const q = m.content.replace('!wen', '').trim()
  const res = await fetch(`${api}/chat`, { method:'POST', headers:{'content-type':'application/json'}, body: JSON.stringify({ user_id: m.author.id, message: q }) })
  const data = await res.json().catch(()=>({reply:'error'}))
  m.reply(data.reply.slice(0, 1900))
})

client.login(token)
