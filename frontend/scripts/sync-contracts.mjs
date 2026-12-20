// Copies the public contract fixtures from the backend, at one schemas release, into contracts/.
import { mkdir, writeFile } from 'node:fs/promises'

const fixtureNames = [
  'building.json',
  'chat-conversation.json',
  'connected-devices.json',
  'devices.json',
  'metric-contract.json',
  'notification-preferences.json',
  'notification.json',
  'telemetry-envelope.json',
  'tenancy-domains.json',
]
const backendRawUrl = 'https://raw.githubusercontent.com/kubeet-labs/ambitwin-backend'
const fetchTimeoutMilliseconds = 10_000

const requestedVersion = process.argv[2]
if (!requestedVersion) {
  console.error('usage: npm run contracts:sync -- <schemas version, e.g. 0.2.0>')
  process.exit(1)
}
const schemasTag = `schemas-v${requestedVersion.replace(/^(schemas-)?v/, '')}`

const fetchedFixtures = await Promise.all(
  fixtureNames.map(async (fixtureName) => {
    const fixtureUrl = `${backendRawUrl}/${schemasTag}/schemas/fixtures/${fixtureName}`
    const response = await fetch(fixtureUrl, {
      signal: AbortSignal.timeout(fetchTimeoutMilliseconds),
    })
    if (!response.ok) throw new Error(`${fixtureUrl}: HTTP ${response.status}`)
    return [fixtureName, await response.text()]
  }),
)

// every fetch succeeds before the first write, so a failed sync leaves the old copy whole
const contractsDirectory = new URL('../contracts/', import.meta.url)
await mkdir(contractsDirectory, { recursive: true })
await Promise.all(
  fetchedFixtures.map(([fixtureName, body]) =>
    writeFile(new URL(fixtureName, contractsDirectory), body),
  ),
)
await writeFile(new URL('VERSION', contractsDirectory), `${schemasTag}\n`)
console.log(`contracts/ now at ${schemasTag}: ${fixtureNames.length} fixtures`)
