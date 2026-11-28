# IMD.FUN beginner tutorial

The main and vertical edits follow the path from installing a wallet to opening a published Swarm result. The 30-second promo covers the core flow. The main cut walks through the Ethereum Mainnet ETH-to-IMD swap and shows a real 0.5 IMD quote for the unsigned practice brief.

| Edition | File | Runtime | Picture |
| --- | --- | ---: | --- |
| Main tutorial | [Download the 4K master](artifacts/video.mp4) | 1:30 | 3840 × 2160, 16:9 |
| Reels, TikTok and Shorts | [Download the vertical edit](tutorial/imd-vertical.mp4) | 1:00 | 1080 × 1920, 9:16 |
| X and Telegram | [Download the promo](tutorial/imd-promo.mp4) | 0:30 | 1920 × 1080, 16:9 |
| Thumbnail | [Download the JPEG](tutorial/imd-thumbnail.jpg) | — | 1920 × 1080 |

The videos use 24 fps H.264, 4:2:0 video and stereo AAC-LC at 48 kHz. The narration is synthesized in English and mixed over an original 88 BPM electronic underscore. English captions are burned into the picture for social playback and included as an optional MP4 subtitle track. Separate SRT files are available for the [main](tutorial/imd-main.en.srt), [vertical](tutorial/imd-vertical.en.srt), and [promo](tutorial/imd-promo.en.srt) cuts.

## Interface and fact checks

- **Token and swap.** On Ethereum Mainnet, the IMD ERC-20 is `0xD34a99Bc0f67aE1bbd63C660e6d0b0dd03E263B7`. The IMD token page presents the integrated ETH/IMD buy panel and links out to the Uniswap swap interface. The tutorial shows the integrated panel routed through Uniswap v4. [IMD token page](https://imd.fun/token/) · [Ethereum Blockscout token record](https://eth.blockscout.com/token/0xd34a99bc0f67ae1bbd63c660e6d0b0dd03e263b7)
- **Wallets.** The recorded homepage picker listed MetaMask, Rabby Wallet, Rainbow and WalletConnect. The tutorial uses MetaMask as the browser-wallet example. The end mark comes from IMD’s published icon. [IMD homepage](https://imd.fun/) · [MetaMask installer](https://metamask.io/download/) · [IMD icon](https://imd.fun/apple-icon.png)
- **Project intake.** The public Launch flow accepted a ceramics portfolio practice brief for a preflight check, suggested Website, exposed optional refinements and displayed a 0.5 IMD quote. This was the pre-signing view. The current quote in the live form is the amount to review. [Launch form](https://explorer.imd.fun/launch) · [IMD documentation](https://imd.fun/docs/)
- **Collaboration and results.** The Squeek Runner record shows distinct builder and reviewer roles and a published site link. Its browser game was opened and played during capture. [Explorer job](https://explorer.imd.fun/jobs/562a5871-9c1a-4fd8-bd9c-54260bb269f2) · [Published game](https://squeek-runner-small-mouse-big-ch.imd.site/)
- **Capabilities.** The official catalogue lists websites, token and contract launches, audits, research, media, indexers and other jobs. The montage illustrates custom briefs. Mobile app, trading-tool, automation and other custom-software examples depend on scoped deliverables and any separate deployment, data or platform requirements. [IMD documentation](https://imd.fun/docs/#what-you-can-make) · [Capabilities endpoint](https://api.imd.fun/requests/capabilities) · [Example NFT and website goal](https://explorer.imd.fun/jobs/96f8cefc-d381-4b39-98c6-2a8ab3913f52)

## Capture boundaries

Public browser captures were recorded on 2026-11-28. Wallet installation, funding, swapping, and closing out the practice request are explained through public interfaces and instructional graphics. Filming stopped at the payment button for the practice brief. No wallet was funded or connected, and no swap or job payment was signed. Squeek Runner is separate, previously published work. Hero and montage artwork are generated illustrations. Browser captures are scaled within the 4K frame.

## Production

The edit uses captured browser footage and panel close-ups, illustrated project cards, and a motion treatment across the opening, montage and end slate. The MP4s and thumbnail are standalone. To reassemble the edits from the bundled media, run `python3 -B tutorial/render.py main vertical promo` from the repository root with Python 3, Pillow, and FFmpeg/ffprobe with libx264 and libass. Reassembly uses the bundled narration and music and works without network access. `tutorial/music.py` contains the score synthesis.

## Export verification

All three final MP4s passed a full decode. The video metadata, runtimes, frame counts, stereo AAC, fast-start layout, English subtitle tracks and matching SRT content were checked. The main cut is 17.92 MiB, the vertical cut is 2.68 MiB, and the promo is 1.35 MiB. The three MP4s and thumbnail total 22.23 MiB.

The social cuts use a lower-bitrate two-pass encode to fit the repository upload limit. Several production stills, the thumbnail and the bundled music were also compressed. The delivered 4K master retains its original encoding.
