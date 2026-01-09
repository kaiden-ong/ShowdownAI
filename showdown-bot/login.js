require('@dotenvx/dotenvx').config()

const WebSocket = require('ws');
const axios = require('axios');

const username = process.env.USER;
const password = process.env.PW;
const format = 'gen5ou';

const PS_WEBSOCKET = 'wss://sim3.psim.us/showdown/websocket';
const PS_LOGIN_URL = 'https://play.pokemonshowdown.com/action.php';

let ws = new WebSocket(PS_WEBSOCKET);
let challstr = '';

ws.on('open', () => {
    console.log('Connected to Pokémon Showdown WebSocket');
});

ws.on('message', async (data) => {
    const lines = data.toString().split('\n');
    for (const line of lines) {
        if (line.startsWith('|challstr|')) {
            challstr = line.split('|challstr|')[1];
            // Login request
            let params = new URLSearchParams();
            params.append('act', 'login');
            params.append('name', username);
            params.append('pass', password);
            params.append('challstr', challstr);
            try {
                const res = await axios.post(PS_LOGIN_URL, params);
                const json = JSON.parse(res.data.substr(1));
                if (json.success) {
                    const assertion = json.assertion;
                    ws.send(`|/trn ${username},0,${assertion}`);
                    console.log('Logged in as', username);
                } else {
                    console.error('Login failed:', json);
                }
            } catch (err) {
                console.error('Login error:', err);
            }
        }
    }
});

ws.on('close', () => {
    console.log('Disconnected from Pokémon Showdown');
});
