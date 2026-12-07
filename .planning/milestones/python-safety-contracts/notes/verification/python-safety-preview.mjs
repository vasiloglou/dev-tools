import { mkdtemp, readFile, writeFile, rm } from 'node:fs/promises'
import { spawn } from 'node:child_process'
import { join } from 'node:path'
import { pathToFileURL } from 'node:url'

const profile = await mkdtemp('/private/tmp/safety-preview-')
const chrome = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
const child = spawn(chrome, ['--headless', '--disable-gpu', '--no-first-run',
  '--disable-background-networking', '--remote-debugging-port=0', `--user-data-dir=${profile}`,
  'about:blank'], { stdio: 'ignore' })
const delay = milliseconds => new Promise(resolve => setTimeout(resolve, milliseconds))
let socket
try {
  let port
  for (let attempt = 0; attempt < 100 && !port; attempt++) {
    try {
      port = (await readFile(join(profile, 'DevToolsActivePort'), 'utf8')).split('\n')[0]
    } catch {
      await delay(100)
    }
  }
  if (!port) throw Error('No Chromium debugger port')
  const [page] = await (await fetch(`http://127.0.0.1:${port}/json/list`)).json()
  socket = new WebSocket(page.webSocketDebuggerUrl)
  const pending = new Map()
  let next = 0
  socket.addEventListener('message', event => {
    const result = JSON.parse(event.data)
    if (pending.has(result.id)) {
      const [resolve, reject] = pending.get(result.id)
      pending.delete(result.id)
      if (result.error) reject(new Error(result.error.message))
      else resolve(result.result)
    }
  })
  await new Promise((resolve, reject) => {
    socket.addEventListener('open', resolve, { once: true })
    socket.addEventListener('error', reject, { once: true })
  })
  function send(method, params = {}) {
    const id = ++next
    return new Promise((resolve, reject) => {
      pending.set(id, [resolve, reject])
      socket.send(JSON.stringify({ id, method, params }))
    })
  }
  for (const [width, height] of [[1440, 1000], [390, 900]]) {
    await send('Emulation.setDeviceMetricsOverride', { width, height, deviceScaleFactor: 1, mobile: width === 390 })
    const loaded = new Promise(resolve => {
      function onMessage(event) {
        if (JSON.parse(event.data).method === 'Page.loadEventFired') {
          socket.removeEventListener('message', onMessage)
          resolve()
        }
      }
      socket.addEventListener('message', onMessage)
    })
    await send('Page.enable')
    const navigation = await send('Page.navigate', { url: pathToFileURL(process.argv[2]).href })
    if (navigation.errorText) throw Error(navigation.errorText)
    await loaded
    const { result } = await send('Runtime.evaluate', {
      expression: '({title: document.title, viewport: innerWidth, content: document.documentElement.scrollWidth, heading: document.querySelector("h1").innerText})',
      returnByValue: true
    })
    if (result.value.viewport !== width || result.value.content > width) {
      throw Error(JSON.stringify(result.value))
    }
    const shot = await send('Page.captureScreenshot', { format: 'png' })
    const path = `/private/tmp/python-safety-pages-${width}.png`
    await writeFile(path, Buffer.from(shot.data, 'base64'))
    console.log(JSON.stringify({width, height, ...result.value, screenshot: path}))
  }
} finally {
  if (socket) socket.close()
  child.kill()
  await delay(400)
  await rm(profile, { recursive: true, force: true, maxRetries: 4, retryDelay: 150 })
}
