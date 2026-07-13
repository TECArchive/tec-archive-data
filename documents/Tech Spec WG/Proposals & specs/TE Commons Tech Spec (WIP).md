# TE Commons Tech Spec

Doc owner:

This document is the final output of the [Tech Spec WG](https://docs.google.com/document/d/1-CY39HVgHcpRFac10FME97pqPclHMrj2YsphOGYUDm8/edit?usp=sharing). It is still a work in progress and is being distilled from the [Implementation and Notes doc](https://docs.google.com/document/d/1ocAYr0UkcQXTMmWx5dQWHJ5EvH2o4eXDwHCvChC7KbQ/edit?usp=sharing).

The TE Commons smart contract footprint is an Aragon DAO on the xDAI network. It will consist of a bonding curve and a conviction voting module, based on the [1Hive Gardens Template](https://github.com/1Hive/gardens-template). The [deployment script](%20https://github.com/TECommons/tec-template/blob/master/scripts/new-dao.js) and [GardensTemplate.sol](https://github.com/TECommons/tec-template/blob/master/contracts/GardensTemplate.sol) are the primary resources for defining the parameters in completeness, but are relatively inaccessible to the TE Commons general audience. 

Daithi’s \`CONFIGURATION.md\` PR [https://github.com/TECommons/tec-template/blob/rinkeby-deployment/CONFIGURATION.md](https://github.com/TECommons/tec-template/blob/rinkeby-deployment/CONFIGURATION.md) 

# First Test Deployment on Rinkeby

We ran into technical issues with xDAI, the decentralized aragon package manager was deployed incorrectly and blocked us from our first xDAI deployment… So we instead made an emergency call and deployed on rinkeby for our first test. The [rinkeby deployment script](%20https://github.com/TECommons/tec-template/blob/rinkeby-deployment/scripts/new-dao.js) and [rinkeby GardensTemplate.sol](https://github.com/TECommons/tec-template/blob/rinkeby-deployment/contracts/GardensTemplate.sol) are what need to be translated into this document now :-D

## Overview

The following Aragon Apps are used in the Gardens Template:

* **“Hooked” Token Manager.**  
  * Controls the Token Engineering Commons Token (TEC).  
  * Most Important Initialized Parameters:  
    * TOKEN\_TRANSFERABLE \- **TRUE**  
* **Dandelion Voting.**   
  * Used for non-financial governance decisions such as changing parameters, or upgrading the DAO Contracts to include new features.  
  * Most Important Parameters:  
    * SUPPORT\_REQUIRED (60%)  
    * MIN\_ACCEPTANCE\_QUORUM (2%)   
* **Tollgate.**   
  * Requires a deposit to propose a vote in Dandelion voting  
    * TOLLGATE\_FEE (3 tokens)  
* **MarketMaker**   
  * Manages the bonding curve for minting and burning TEC.  
  * Most Important Parameters:  
    * Set the Hatch start exchange rate PRESALE\_EXCHANGE\_RATE (0.0001 tDAI/testTEC)  
    * PRESALE\_GOAL (300 tDAI)  
    * PRESALE\_PERCENT\_FUNDING\_FOR\_BENEFICIARY (35%)  
    * VESTING\_CLIFF\_PERIOD (3 days)  
* **Reserve Vault.**   
  * Stores the collateral that the MarketMaker uses to back the TEC token.  
    * Use default agent app or vault app: USE\_AGENT\_AS\_VAULT (false)  
* **Funding Pool Vault**  
  * Stores the funds that are used to support Public Goods.  
    * Use default agent app or vault app: USE\_AGENT\_AS\_VAULT (false)  
* **Redemptions**  
  * An escape hatch of sorts that allows anyone with TEC tokens to have claim over all assets held in the smart contracts  
    * Vault address: \_vault  
    * TokenManager address: \_tokenManager  
    * Unique list of redeemable tokens: \[\]\_redeemableTokens  
* **Conviction Voting.**   
  * Manages the governance the of Funding Pool Vault	  
  * Most Important Parameters:  
    * Whether to use conviction voting or finance: USE\_CONVICTION\_AS\_FINANCE (true)  
    * Half life (time to reach 50% conviction): ~~(grab from script)~~  
    * Max ratio: ~~(grab from script)~~  
    * Min threshold: ~~(grab from script)~~  
    * Min effective supply: ~~(grab from script)~~

## Detailse

Here is a list of all of the Parameters we are setting and explanations on what they do

## **“Hooked” Token Manager.**

Controls the Token Engineering Commons Token (TEC) itself. It interacts with the bonding curve of course but has nothing to do with it directly.

It sets the Token Name and Ticker Symbol for teh TEC token:   
\`\`\`  
ORG\_TOKEN\_NAME \= "Token Engineering Commons TEST Token"  
ORG\_TOKEN\_SYMBOL \= "TESTTEC"  
TOKEN\_DECIMALS \= uint8(18)

\`\`\`

It sets if the TEC token is Transferable or not, which means, it the token

\`\`\`  
bool private constant TOKEN\_TRANSFERABLE \= false;  
\`\`\`

**Dandelion Voting.** 

The Dandelion Voting App is used for non-financial governance decisions such as changing parameters, or upgrading the DAO Contracts to include new features. This is where TEC token holders can really change the token economy and governance rules. Conviction Voting is for spending funds, and polling the community, Dandelion Voting controls everything else (at least for this deployment).

**Support Required** is the percent of people that voted that need to vote yes to pass a proposal. This is set to 60%.  
\`\`\`  
const SUPPORT\_REQUIRED \= 0.6 \* ONE\_HUNDRED\_PERCENT  
\`\`\`

**Quorum Required** is the percent of people that need to vote at all for the proposal to be valid. If less than this % of people vote, then the proposal will fail

\`\`\`  
const MIN\_ACCEPTANCE\_QUORUM \= 0.02 \* ONE\_HUNDRED\_PERCENT  
\`\`\`

\`\`\`  
const VOTE\_DURATION\_BLOCKS \= 3 \* DAYS / 5 // 3 days  
\`\`\`

**Buffer Blocks** say how long after the vote that passes and is executed that the people who voted yes have to wait before their tokens can be unlocked to exit the DAO… I think we should double check\! I am really not sure about this one… it is my best guess\!  
\`\`\`  
const VOTE\_BUFFER\_BLOCKS \= 8 \* HOURS / 5 // 8 hours  
\`\`\`

**Execution Delay Blocks** say how many blocks before the vote that passes can be executed, the point here is that before these changes take effect, the people that voted no or didnt vote at all, they have this much time to exit the dao if they disagree with the vote that passed.  
\`\`\`  
const VOTE\_EXECUTION\_DELAY\_BLOCKS \= 24 \* HOURS / 5 // 24 hours  
\`\`\`

\`\`\`  
const USE\_AGENT\_AS\_VAULT \= false  
\`\`\`

**Tollgate**

The Tollgate is for Dandelion voting only, not Conviction Voting, it requires a deposit to propose a vote to dandelion voting… I can’t remember what the rules are around getting the deposit back… but that should be stated here.

**Tollgate Fee**  
\`\`\`  
const TOLLGATE\_FEE \= 3 \* ONE\_TOKEN  
\`\`\`

**MarketMaker**

The Collateral token is tDAI, this is a token that was made just for this deployment and Sem :  
\`\`\`  
COLLATERAL\_TOKEN\_NAME \= "Test DAI"  
COLLATERAL\_TOKEN\_SYMBOL \= "tDAI"  
COLLATERAL\_TOKEN\_DECIMALS \= 18  
COLLATERAL\_TOKEN\_TRANSFERS\_ENABLED \= true  
COLLATERAL\_BALANCE \= 10e23

const collateralTokenAddress \= '0x0000000000000000000000000000000000000000'   
\`\`\`

\`\`\`  
const PRESALE\_GOAL \= 300 \* ONE\_TOKEN  
\`\`\`  
\`\`\`  
const PRESALE\_PERIOD \= 7 \* DAYS  
\`\`\`  
const PRESALE\_EXCHANGE\_RATE \= 0.0003 \* FUNDRAISING\_ONE\_TOKEN  
const VESTING\_CLIFF\_PERIOD \= 3 \* DAYS  
const VESTING\_COMPLETE\_PERIOD \= 3 \* 7 \* DAYS // 3 weeks  
const PRESALE\_PERCENT\_SUPPLY\_OFFERED \= FUNDRAISING\_ONE\_HUNDRED\_PERCENT  
const PRESALE\_PERCENT\_FUNDING\_FOR\_BENEFICIARY \= 0.35 \* FUNDRAISING\_ONE\_HUNDRED\_PERCENT  
const OPEN\_DATE \= 0  
const BUY\_FEE\_PCT \= 0.2 \* ONE\_HUNDRED\_PERCENT  
const SELL\_FEE\_PCT \= 0.2 \* ONE\_HUNDRED\_PERCENT

// Create dao transaction four config  
const VIRTUAL\_SUPPLY \= 2 // TODO  
const VIRTUAL\_BALANCE \= 1 // TODO  
const RESERVE\_RATIO \= 0.1 \* FUNDRAISING\_ONE\_HUNDRED\_PERCENT

**Reserve Vault**

**Funding Pool Vault**

**Redemptions**

\`\`\`  
const USE\_CONVICTION\_AS\_FINANCE \= true  
\`\`\`

**Conviction Voting.** 

const scale \= n \=\> parseInt(n \* 10 \*\* 7\)  
const HALFTIME \= 0.25 \* DAYS //  
const BLOCKTIME \= 15 // 15 rinkeby, 13 mainnet, 5 xdai  
const CONVERTED\_TIME \= 1/BLOCKTIME \* HALFTIME  
const DECAY \= 1/2 \*\* (1/CONVERTED\_TIME) // alpha  
const MAX\_RATIO \= 0.25 // 25 percent  
const MIN\_THRESHOLD \= 0.05 // 5 percent  
const WEIGHT \= MAX\_RATIO \*\* 2 \* MIN\_THRESHOLD // determine weight based on MAX\_RATIO and MIN\_THRESHOLD  
// const MIN\_EFFECTIVE\_SUPPLY \= 0.0025 \* ONE\_HUNDRED\_PERCENT // 0.25% minimum effective supply

\-----------------------------older nots for copy pasting-------------------------------------

**Review the parameters:**

* **Hooked Token Manager.**  
  * Name: Token Engineering Commons TEST Token?  
  * Symbol: TECTEST?  
  * Decimals: 18?  
  * Max supply? 34,000,000,000  
  * Transferable: Yes (for testing proposes)  
* **Dandelion Voting.**  
  * Support required: 60%  
  * Min acceptance: 2%  
  * Duration: 3 days  
  * Buffer: 8 hour  
  * Execution delay: 24 hour  
* **Tollgate.**  
  * Fee token: xDAI  
  * Fee amount: 3 xDAI  
* **Aragon Fundraising.**  
  * Collateral token: xDAI  
  * Hatch price: 0.0003 xDAI/TECTEST  
  * Hatch goal: 10 xDAI minimum 300 xDAI max  
  * Hatch funding period: 7 days  
  * Hatch Tribute (reserve/funding pool ratio): \~2 (65/35 to start)  
  * CVesting cliff: 3 days  
  * Vesting curve: 3 weeks  
  * Initial price: 0.0006  
  * Expected growth: TBD  
  * Exit Tribute: 20%?  
  * Entry Tribute: 0%?  
  * Tribute Destination: Funding Pool Vault  
  * CSTK to xDAI ratio \= 100 CSTK \- cap of 1 xDAI for hatch  
  * Impact hours Ratio: 1 IH \= 1 TEC  (will need to be adjusted)  
* **Reserve Vault.** Stores the collateral token, so the TEC token is effectively backed by it.  
* **Funding Pool Vault.** When a token is converted back to the collateral token, an exit tribute is sent to the funding pool to be managed by the DAO.  
* **Redemptions.**  
  * Redeemable tokens: TESTTEC  
* **Conviction Voting.**  
  * Half life (time to reach 50% conviction): 12 hours  
  * Max ratio: 40%  
  * Min threshold: 0.5%  
  * Min effective supply: 10%

The Final TE Commons deployment contains the following apps (most parameters are still TBD):

* **Hooked Token Manager.** It controls the Token Engineering Commons token (TEC).  
  * Name: Token Engineering Token?  
  * Symbol: TEC?  
  * Logo?  
  * Decimals: 18?  
  * Max supply?  
  * Transferable: No  
* **Dandelion Voting.** Used to update DAO configuration.  
  * Support required: TBD  
  * Min acceptance: TBD  
  * Duration: TBD  
  * Buffer: TBD  
  * Execution delay: TBD  
* **Tollgate.** Used to avoid spammy votes.  
  * Fee token: xDAI  
  * Fee amount: TBD  
* **Aragon Fundraising.** Converts a collateral token to TEC and otherwise.  
  * Collateral token: xDAI  
  * Hatch price: TBD  
  * Hatch goal: TBD  
  * Hatch funding period: TBD  
  * Hatch Tribute (reserve/funding pool ratio): TBD  
  * Vesting cliff: TBD  
  * Vesting curve: TBD  
  * Initial price: TBD  
  * Expected growth: TBD  
  * Exit fee: TBD  
* **Reserve Vault.** Stores the collateral token, so the TEC token is effectively backed by it.  
* **Funding Pool Vault.** When a token is converted back to the collateral token, an exit tribute is sent to the funding pool to be managed by the DAO.  
* **Redemptions.** You can claim a portion of the funding pool by burning your TEC tokens.  
  * Redeemable tokens: TEC  
* **Conviction Voting.** Manages the Funding Pool Vault.  
  * Half life (time to reach 50% conviction): TBD  
  * Max ratio: TBD  
  * Min threshold: TBD  
  * Min effective supply: TBD

We are also going to deploy a [Custom Conviction Voting Interface](https://github.com/1Hive/conviction-voting-interface) to interact with the DAO, which has to be improved during the following two months. Some of those improvements will be:

* Generalize to support any DAO, not only Aragon Conviction Funding.  
* Add a custom interface to convert between the collateral token into TEC.  
* Some UI/UX fixes.

# The Hatch

The Hatch is the period in which the Trusted Seed (CSTK token holders and other trusted Token Engineering Community members) can obtain TEC tokens at an initial price before the bonding curve is open. An initial distribution of TEC tokens will also be minted for contributors to the cultural build as tracked by Impact Hours.

In order to set up the Hatch we are going to use the Aragon Fundraising [Presale contract](https://github.com/1Hive/marketplace-app/blob/master/apps/presale/contracts/Presale.sol), which has the following parameters:  
![][image1]

A quick refresher on how the vesting cliff and vesting curve look can be found [here](https://gust.com/marketing_assets/launch/blog/startup-vesting-protects-companies-01-938af03603b7257b0492a695bf549603113ae6ba7470be5b23560b4034698256.png).

Only TEC Hatch token holders can contribute to the hatch, these tokens will be distributed to CSTK Token holders and other trusted members of the Token Engineering Community. We can use Aragon's permissioning system to give any account the CONTRIBUTE\_ROLE and set up an [ACL oracle](https://forum.aragon.org/t/about-acl-oracles/1805) to limit their contribution to the amount of TECH (TEC Hatch) and CSTK tokens they have. It needs a slight change in the Presale contract to add parameters to the permissions.

Documentation for Presale app:

* [Configuring the presale campaign](https://fundraising.aragon.black/overview/pre-sale)  
* [Initiating and participating in the Presale campaign](https://fundraising.aragon.black/overview/untitled)

## Cultural build

We are also rewarding people for contributing time to TEC during this build phase following the [Acknowledging & Rewarding Contributions](https://docs.google.com/document/d/1P_W9u5Tk1xTRfP2_c3k7iN4whmb6JGP_LwRou_ZqN4E/edit#) Proposal. We have been tracking the impact hours awarded each 2-week period in the [TEC Praise Quantification spreadsheet](https://docs.google.com/spreadsheets/d/1qvmwwlUHnQWYc2JQRoE1Qo_IKx6a4CI9ehWIMvkiqFc/edit#gid=[REDACTED]).

The Aragon Fundraising app is not designed to reward initial participants with tokens without providing funds to the reserve and funding pool, but we can mint those tokens [when we set up the DAO](https://github.com/1Hive/gardens-template/blob/master/contracts/GardensTemplate.sol).

# Test Roadmap

## Phase 0: Week October 8-15th

**Main goal:** deploy the Test TEC DAO.

These will be the test parameters:

* **Hooked Token Manager.**  
  * Name: Token Engineering Commons TEST Token?  
  * Symbol: TECTEST  
  * Decimals: 18  
  * Max supply? 34,000,000,000  
  * Transferable: Yes (for testing proposes)  
* **Dandelion Voting.**  
  * Support required: 60%  
  * Min acceptance: 2%  
  * Duration: 3 days  
  * Buffer: 8 hour  
  * Execution delay: 24 hour  
* **Tollgate.**  
  * Fee token: xDAI  
  * Fee amount: 3  
* **Aragon Fundraising.**  
  * Collateral token: xDAI  
  * Hatch price: 0.0003 xDAI/TECTEST  
  * Hatch goal: 10 xDAI  
  * Hatch funding period: 7 days  
  * Hatch Tribute (reserve/funding pool ratio): \~2 (65/35 to start)  
  * Vesting cliff: 3 days  
  * Vesting curve: 3 weeks  
  * Initial price: 0.0006  
  * Expected growth: TBD  
  *   
* **Redemptions.**  
  * Redeemable tokens: TESTTEC  
* **Conviction Voting.**  
  * Half life (time to reach 50% conviction): 12 hours  
  * Max ratio: 40%  
  * Min threshold: 0.5%  
  * Min effective supply: 10%

We also code the ACL oracle to give permission to CSTK tokenholders to contribute to the hatch, and figure out a way to also recognise other trusted members of the TEC.

We will set up permissions to destroy the DAO and recover the funds when the test ends. All funds used in this test that are not spent will be donated to [our gitcoin grant](https://gitcoin.co/grants/1155/token-engineering-commons).

## Phase 1: Week October 15-22th

**Main goal:** test the hatch.

The hatch starts and ends at this period. We will have a hatch funding period of 7 days, from October 15th to October 22th. All the members of this group contribute to the hatch and receive vested TESTTEC in return.

We may want to build a custom frontend to do so.

Despite the Hatch being relatively simple, the reason we take it is a week is that it might take some time to get everyone set up on xDAI and comfortable with the tools they will need to understand how to interact with this rough prototype. These tools are:

* The Aragon UI (will be linked when live)  
* [https://metamask.io/](https://metamask.io/)  
  * [On xDAI](https://metamask.io/) [https://www.xdaichain.com/for-users/wallets/metamask/metamask-setup](https://www.xdaichain.com/for-users/wallets/metamask/metamask-setup)   
* [https://blockscout.com/](https://blockscout.com/poa/xdai/tokens/0xc4fbE68522ba81a28879763C3eE33e08b13c499E/token-transfers) 

## Phase 2: Week October 22-29th

**Main goal:** test conviction voting.

Everybody should have TESTTEC tokens to vote on conviction voting. Note that for this test the funding pool will have 3.5 xDAI, and proposals can only ask for 40% max each time, so we recommend you to ask for less than a dollar.

This week a custom interface for conviction voting should be built and deployed for TEC. We will also need the TEC forum in place, so people can do test proposals there (then they will be deleted).

## 

## Phase 3: Week October 29-November 5

**Main goal:** test the bonding curve interface.

This week we need to have an interface to convert xDAI into TESTTEC tokens and vice versa. For that we can use [Aragon Convert](https://github.com/aragon/convert.aragon.org), or maybe Honeyswap itself.

After this week, the Test 1 will end, and the DAO will be destroyed.

# Open questions

* What name, symbol and logo will have the TEC token?  
* How do we discuss parameters with the rest of the community?  
* Should we use xDAI (native token) or wxDAI (ERC-20 standard token)? Are all the contracts adapted to be using the native token?  
* Do we want the redemptions app? This allows people to exchange their TEC tokens by a portion of the funding pool.  
* What are the implications of TEC non-transferable tokens? Do all apps work with them?  
* 

\--------------------------------------------------- Meeting Notes \------------------------------------------------------

## Notes Tech Spec call Monday Oct 12 

## AGENDA 

**Intentions, distractions for the call** 

**Main goal:** Identify and Divide the work that is needed to deploy the Test TEC DAO.

* 

We also code the ACL oracle to give permission to CSTK tokenholders to contribute to the hatch, and figure out a way to also recognise other trusted members of the TEC.

We will need to set up permissions to destroy the DAO and recover the funds when the test ends. All funds used in this test that are not spent will be donated to [our gitcoin grant](https://gitcoin.co/grants/1155/token-engineering-commons).  


[image1]: <data:image/png;base64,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>