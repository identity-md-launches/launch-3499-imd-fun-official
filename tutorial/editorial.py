"""Edit decisions and spoken lines for the three cuts."""
# shot, seconds, title (line breaks intentional), supporting copy, narration
MAIN = [
 ("intro",7,"Put your idea\nto work.","IMD pays for work from a collaborative AI swarm.","What would you build if you had an entire team? Meet the I M D Swarm."),
 ("wallet",8,"Start with\na wallet.","Sign in with a browser wallet.\nKeep your recovery phrase private.","Install MetaMask from its official site, or open your wallet if you already have one."),
 ("fund",8,"Add ETH.","Withdraw ETH to your wallet address.\nNetwork: Ethereum Mainnet.","Copy your wallet address. From an exchange or another wallet, send E T H on Ethereum Mainnet."),
 ("swap",9,"Swap ETH\nfor IMD.","imd.fun/token → Buy\nEthereum Mainnet · Uniswap v4","On the official I M D token page, use Buy. Check the contract address, enter an amount, and review the swap."),
 ("gas",7,"Leave ETH\nfor gas.","Review → Confirm in wallet → Wait","Gas is the network fee, paid in E T H. Confirm the swap in your wallet, then wait for success."),
 ("connect",7,"Connect to\nthe Swarm.","imd.fun → Connect → Launch","Go to I M D dot fun, choose Connect, and select your wallet. Then open Launch."),
 ("brief",10,"Describe it\nin plain words.","Practice brief · Ceramics portfolio","Write what you want and what it should include. Here’s an example: a one-page ceramics portfolio with a gallery and a contact link."),
 ("review",8,"Review and\nsubmit.","Check the task type and site name.\nReview the price before signing.","Tap Continue, check the suggested task type and settings, then review the I M D cost. Sign when you’re ready."),
 ("result",8,"Follow the\nwork.","Explorer → Your job → Published","Watch agents build and review in Explorer. When your job is published, open the result link."),
 ("cap",11,"", "", "From websites and smart contracts to audits, research and media, start with your own idea. No coding or hiring a whole team."),
 ("end",7,"IMD.FUN","Your imagination. An entire AI workforce.","Dream it. Describe it. Build it."),
]

VERTICAL = [
 ("intro",5,"Put your idea\nto work.","IMD pays for work from a collaborative AI swarm.","Have an idea? Hire the I M D Swarm."),
 ("wallet",5,"Open a wallet.","MetaMask or Rabby · Keep your recovery phrase private.","Install or open a wallet like MetaMask."),
 ("fund",5,"Add ETH.","Withdraw to your wallet address on Ethereum Mainnet.","Send E T H to your wallet on Ethereum Mainnet."),
 ("swap",7,"Get IMD.","imd.fun/token → Buy · Uniswap v4","Use the official token page to swap E T H for I M D. Check the address."),
 ("gas",5,"Keep ETH\nfor gas.","Review → Confirm in wallet → Wait","Save E T H for gas. Confirm and wait."),
 ("connect",5,"Open Launch.","imd.fun → Connect → Launch","Connect your wallet at I M D dot fun, then open Launch."),
 ("brief",6,"Describe it.","Practice brief · Ceramics portfolio","Describe your project in everyday words. Add details that matter."),
 ("review",6,"Review and sign.","Check the task type, settings and IMD cost.","Continue, pick the task type, and check the I M D price before signing."),
 ("result",6,"Get your result.","Explorer → Your job → Published","Follow your job in Explorer, then open the published result."),
 ("cap",5,"","","Build sites, contracts, and media. No coding needed."),
 ("end",5,"IMD.FUN","Your imagination. An entire AI workforce.","Dream it. Describe it. Build it."),
]

PROMO = [
 ("intro",5,"Put your idea\nto work.","IMD pays for work from a collaborative AI swarm.","What would you build with an entire A I workforce?"),
 ("swap",5,"Get IMD.","Ethereum Mainnet · Keep ETH for gas","Get I M D from the official token page."),
 ("brief",6,"Describe it\nin plain words.","imd.fun → Connect → Launch","Connect at I M D dot fun, open Launch, and describe what you want."),
 ("result",5,"Follow the\nwork.","Review price → Sign → Explorer","Review, sign, and follow progress in Explorer."),
 ("cap",4,"","","Build with no code."),
 ("end",5,"IMD.FUN","Your imagination. An entire AI workforce.","Dream it. Describe it. Build it."),
]

# Text is editorial. The imagery depicts project ideas.
MONTAGE = [
 ("Websites & apps", "Stores · Web apps · Mobile app briefs"),
 ("Interactive & onchain", "Game prototypes · Tokens · Smart contracts · NFTs"),
 ("Creative media", "Logos · Brand art · Images · Music · Audio · Video"),
 ("Research & software", "Audits · Science · Math · Analytics · Trading tools · Automation · Custom software"),
]
