# PhoneDeck

Turn a spare Android phone into a status screen and button deck for your Mac and Windows computers.

![Clock](images/clock.png)
![Status](images/status.png)
![Deck](images/deck.png)

- **Clock**: full-screen animated clock faces when the phone is idle
- **Status**: CPU, GPU, memory, disks, network and the busiest apps, for every computer
- **Deck**: media, volume, window layout, screenshot, lock, sleep, restart and more

There is no account and no PhoneDeck server. The phone talks straight to your computers over your own [Tailscale](https://tailscale.com) network.

## Install

**1. Set up Tailscale** on the computer and the phone, signed in to the same account. The free plan is enough.

**2. On a computer that is always on**, run one line. No administrator password needed.

Mac, in Terminal:

```bash
curl -fsSL https://github.com/yahoai/phonedeck-app/releases/latest/download/install.sh | bash
```

Windows, in PowerShell:

```powershell
irm https://github.com/yahoai/phonedeck-app/releases/latest/download/install.ps1 | iex
```

It asks whether your phone should open PhoneDeck from this computer. Answer **yes** on this first one. If Tailscale asks you to turn on HTTPS, open the link it shows and accept.

**3. On the phone**, scan the QR code shown in the terminal window, open it in Chrome, then choose menu > **Add to Home screen**.

**More computers?** Run the same line on each one and answer **no**. They show up on the phone within a minute, with nothing to scan or register.

**Want another name?** The installer asks for the name shown on the phone. To change it later, run the same line again.

## Permissions on a Mac

Window layout and media buttons need **System Settings > Privacy & Security > Accessibility** (the app is listed as Python). Restart, shut down and empty trash ask for permission the first time.

## Updates

When a new version is out, **Update available** appears on the phone with what changed. Nothing is installed until you tap **Update**. If a new version doesn't start, the previous one comes back by itself.

An update replaces `agent/actions.json`, including any changes you made to it.

## Remove

Mac:

```bash
curl -fsSL https://github.com/yahoai/phonedeck-app/releases/latest/download/install.sh | bash -s -- --remove
```

Windows:

```powershell
$env:PHONEDECK_REMOVE = 1; irm https://github.com/yahoai/phonedeck-app/releases/latest/download/install.ps1 | iex
```

## Good to know

- Any device on your Tailscale network can see the status and press the buttons, including restart and shut down. Don't share a computer running PhoneDeck with people you don't trust.
- PhoneDeck contacts GitHub every 3 hours to look for a new version, and 1.1.1.1 and 8.8.8.8 to check your connection. It sends no usage data.
- A speed test runs only when you tap it, and can use 1 to 2 GB.
- Needs macOS on Intel or Apple silicon, or Windows 10 or 11.

## Problems?

Open an [issue](https://github.com/yahoai/phonedeck-app/issues) and attach the log:

- Mac: `~/Library/Logs/com.phonedeck.agent.log`
- Windows: `%LOCALAPPDATA%\PhoneDeck\agent\agent.log`

## License

Free to use, not open source. See [LICENSE](LICENSE). Third-party notices are in [licenses.txt](licenses.txt).
