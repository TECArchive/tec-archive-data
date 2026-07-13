# **Rewards WG Notes \- 2021**

## **Dec 15**

Status updates:

* ~~Rewards WG Startup~~  
* First quant, preparations and execution **@**   
* SourceCred meeting tracker bot **@**  
* SourceCred pollen bot **@ @**  
* Praise backend/frontend **@ @**  
* Allocation, distribution and analysis **@ @ @**

Discussion:

* 

Let's revisit the roadmap and do some planning:

* Trial quant date  
* SourceCred parameters work session  
* First quant analysis

## **Dec 15**

Status updates:

* ~~Rewards WG Startup~~  
* First quant, preparations and execution **@ (,)**  
* SourceCred meeting tracker bot **@**  
* SourceCred pollen bot **@ @**  
* Praise backend **@ @**  
* Praise frontend **@**  
* Allocation, distribution and analysis **@ @ @** 

### **The R.A.D.D demo\!**

## **Dec 8**

Status updates:

* Rewards WG Startup **@**  
  * Manifesto is done and up on the forum  
  * Closing this stream\!  
* First quant, preparations and execution **@ (,)**  
  * First sync last friday  
  * Delegated tasks  
    * Created onboarding document  
    * Plan a synchronous call  
  * Not many blockers left  
  * Will make a template for onboarding and review calls  
  * Animated tutorial post first quant  
  * Reward board is set up  
    * Ready to be used  
  * Params need to be decided  
  * Call to action during community call  
    * Explain to community members what being a contributor means  
    * You can help making the rewards system awesome buy participating  
  * Setting up SourcCred  
    * We need to use best practices  
    * Optimising the params will take some time  
* SourceCred meeting tracker bot **@**  
  * One difficulty is how do we link meeting participants with SourceCred identities  
  * Ideally we would like the plugin to be able to subscribe to events information from different sources  
* SourceCred pollen bot **@ @**  
  * Pollen bot is almost done  
  * Some config options left to be done  
  * Have created a dummy GitHub user to let the pollen write to other repositories  
* Praise backend **@ @**  
  * Slow progress  
  * MVP version will not be done by next week  
* Praise frontend **@**  
  * Finished period screen with dummy data  
  * Working on endless scroll on main page  
* Allocation, distribution and analysis **@ @ @**  
  * Good version of Jupyter notebook  
  * Demo next week

Discussion:

* Delay the trial quant  
  * Jan 5, trial quant  
  * Jan 12, trial quant analysis  
* WG funding proposal?  
  * No funding besides the Reward Board funding  
* Rewards params  
  * **@** starts a thread and makes a table for the params  
* Survey results \- the human experience on the other side of praise  
  * shared results  
  * [https://docs.google.com/presentation/d/1PpP3yRsvyfgJvZPL2GH0paeHRMHdQEEzsRxjpu1u1w8/edit?usp=sharing](https://docs.google.com/presentation/d/1PpP3yRsvyfgJvZPL2GH0paeHRMHdQEEzsRxjpu1u1w8/edit?usp=sharing)  
  * [https://docs.google.com/spreadsheets/d/1JRIKPiJ1bGCytAEg-lI1KK4KOMJ19BM02jtqUqLksVg/edit?usp=sharing](https://docs.google.com/spreadsheets/d/1JRIKPiJ1bGCytAEg-lI1KK4KOMJ19BM02jtqUqLksVg/edit?usp=sharing)

## **Dec 1**

* Status updates:

  * **Rewards WG Startup** ()  
    * Reviewing the WG manifest  
    * Need to define quantifier role  
    * Are quantifiers automatically added as members to the WG?  
      * Not automatically  
    * Clarification: Rewards WG manages many workstreams:  
      * Development of Praise and the Rewards System upgrade  
      * The Reward Board, managing the quantifications and praise periods  
      * The quantification work done each quant period  
  * **First quant, preparations and execution** ()  
    * Just started the Reward Board on xDAI  
    * Discord roles made for quantifiers and reward board members  
    * Started doc for Reward Board guide and requirements  
    * Will be making a similar doc for Quantifiers  
  * **SourceCred meeting tracker bot** ()  
    * We will try to use events from the Discord API to track when users enter and leave meetings  
    * Perhaps ready by next week  
  * **SourceCred pollen bot** (,,)  
    * Bot is up and running on hidden channel  
    * Our SourceCred instance needs updating  
    * Then the pollen bot will be live  
  * **Praise backend / frontend** (,,,)  
    * Praise UI demo  
  * **Allocation, distribution and analysis** (,,)  
    * Work progressing

    * Interesting new visualisation from the Governauts research group, can we add something similar?

       Untitled

* Discussion:

  * : Should we reduce the powers of the reward board so that it only has the power to ratify the received quantification, or send it back to re-quantify if they find issues.  
    * Yes, the board ratifies or denies the quantification  
    * Denying the quantification means quantifier group will have to look at it again and make changes  
    * At least one Reward Board member should always join the post quant analysis done by the quantifier group. Mostly as an advisor.  
  * : Setting up the Reward Board  
    * Vote changed to 36 hours 😬  
      * feels strongly about 24 hours  
      * makes new one  
  * : Trial quant planning?  
    * Praise will not be finished by Dec 8  
      * : Let's push it forward one week to Dec 15  
    * Quantifiers for trial quant will mostly be Reward Board members and others with experience willing to discuss the quant process in detail  
    * , for a 2 week rewards period:  
      * Quantifications would take place the following week  
      * Mon-fri  
      * Analysis and distribution session on the friday  
      * Distribution happens over the weekend  
    * Dates for trial quant:  
      * Dec 15, quant starts  
      * Dec 20, extra session?  
      * Dec 22, post quant analysis and distribution  
  * : WG specific param parties  
    * Special param party planned after next WG meeting, Dec 8  
  * : Identities  
    * Can we use praise a source of data used to create verifications?  
    * Verified by praise\!  
      * Generate POAP to users meeting certain criteria over a time period:  
        * Sent X number of praise to X number of individiual users  
        * Received X number of praise to X number from individiual users  
        * Meet the criteria to get the POAP "Active TEC community member"  
      * Use POAP in combination with TEC token ownership to get access to Snapshot votes  
        * : Not easily added to Conviction Voting or TAO voting  
    * A system for decentralised identities is potential a big and complex project  
      * Other verifications  
      * Reputation  
      * Common identities  
    * Question for next time: Is the POAP interesting to pursue even

## **Nov 24**

Status updates:

* **Rewards WG Startup** ([REDACTED])  
  * Manifesto finished  
* **First quant, preparations and execution** () \- wants to help recruiting quantifiers  
* **SourceCred meeting tracker bot** ()  
  * Use Discord Events instead of Google Calendar  
  * Something to show this week  
  * Trial run i graviton session  
    * Went well  
* **SourceCred pollen bot** (,,)  
  * We'll customize the 1hive bot for our needs  
  * It links discord, discourse, github, eth to a single sourcecred identity  
* **Praise backend** ()  
* **Praise frontend** ()  
* **Allocation, distribution and analysis** ()

### **Discussion**

**Roadmap:**

* Trial run, Dec 8  
* First quant, Dec 22

**Rewards WG Startup:**

* WG manifesto is mostly done:  
* 

**First quant:**

* takes lead on first quant prep and execution  
* What needs to be done:  
  * Finalise SourceCred parameters

  * Recruit quantifiers

  * Describe the quantifier role in a forum post

  * See all issues here

     [First quant \- preparations and execution](https://app.notion.com/First-quant-preparations-and-execution-df927dd3bff140b59588e9975c1a0a5a?pvs=21)

**SourceCred meeting tracker bot:**

* Do we primarily reward total amount of time spent in meetings or number of meetings attended?  
* Can we put a cap on the amount of grain / rewards can be generated from meeting attendance?

**Allocation, distribution, analysis:**

* Quantifiers: do we split the reward equally as a fixed sum, or do we award an amount per praise quantified (so people who quant members with lots of praise would get more) ?

## **Nov 17**

Attending:,,,,,,,,, 

Ongoing work streams:

* **SourceCred bots**  
  * Making the bot work with the calendar iCal feed  
  * Extend the bot to send a message after the meeting  
* **1Hive pollen bot**  
  * Can we get help setting that up?  
* **Praise backend**  
* **Praise frontend**  
* **Allocation, distribution and analysis**  
  * Repo has been set up  
  * created an example script  
  * How will funds be split between praise and sourcecred  
    * Committee proposes a split of funds  
  * Can we rely on the token distribution calculated by SourceCred?  
    * Yes, let's start with that assumption, that we can tweak the SourceCred params in such a way that we get the kind of token distribution we want.  
* **Identity management**  
  * Early research phase, try to define the proposed solution  
  * After that, move on to secure funding  
* **Hot topics**  
  * Rewards board or Rewards WG?  
    * Meeting agreed it makes sense transforming board into a WG  
    * Can we have someone tweet about this team creation?  
  * Break up the first quant?  
    * Yes, let's break up the quant into several smaller quants to make the work load manageable  
    * Also, let't make a trial run with real data before the first quant  
      1. Purpose with trial run would be to try out params  
* **Rewards Committee**  
  * Pace of work, next steps  
    * Look into SourceCred params (,)  
  * Compensation  
    * Funding proposal for WG  
  * Who would like to recruit Quantifiers?  
    * ,,   
  * We should write a forum post about the Quantifier role  
    * offered to write forum post  
  * : Let's do onboarding sessions for quantifiers  
  *   
    * How do make sure Quantifiers have up to date information about what goes on in the community?  
    * How to we convey the importance of a contribution to the quantifiers?  
    * Can we have some community activity requirement, making sure quantifiers know what goes on in the community?

## **Nov 10**

In addition to status updates for all work streams, this meeting we will go into depth about the Rewards Committee. The first half of the meeting will be reserved for status updates and any short discussions around those updates. Last 30 mins we reserve for Rewards Committee talk.

Ongoing work streams:

* SourceCred bots @  
  * Slash commands for the meeting tracker bot  
  * Track duration person stays on call  
  * Investigate making a SourceCred plugin instead of routing data through Discord  
* Praise backend @  
  * I started implementing a single account entity.  
  * I plan to finish this week with the creation of praise from various sources.  
* Praise frontend @ @ @  
  * Slow frontend developments last week.  
  * did some work on the praise period detil screen  
* Allocation, distribution and analysis @ @ @  
  * Important to know what we want to distill from the raw data, what we want to measure  
  * Agree on 4-6 things to show  
  * : "When a metric becomes a goal it ceases to be a metric"  
  * Rewards System research group will be looking into that, what will be good metrics  
  * Write a forum post to  
* Identity management @  
  * I have begun talks with SourceCred about an external identity and account verification service based on Ceramic IDX.  
* Rewards Committee @ @  
  * The rewards committee is just starting up, we selected initial committee members:  
    * ,,,,,,,,   
  * More committee notes: [Rewards committee](https://docs.google.com/document/d/1NPab5Scj-Y_Z6R7glYIOKAtwbBgMwO_PMj7IwueRGFA/edit#)  
  * Members interests:  
    * :  
      * Treasury  
      * Sourcecred parameters / instance maintenance  
      * Conversations / discussions about creating healthy culture using rewards systems  
      * Collectively analysing data  
      * Sourcecred steward/ delegate  
    *   
      * onboarding /offboarding identities in sourcecred to make the distributions  
      * Support the DAO management/ create agents/ submit proposals  
      * Parameters setting  
    *   
      * Praise system delegate  
      * Manage praise parameters  
      * Reward system update project manager  
      * Help to build a clear process for the committee  
      * diagraming  
    *   
      * Data analysis  
      * Comms  
      * Onboarding  
    *   
      * Review the quants  
      * Analytics for the mvp progress/ wireframes  
      * Aragon DAO support  
    *   
      * Platform support  
      * Backup system support  
      * Bot creation  
      * integrations/ cross platform  
      * onboarding  
    *   
      * Support comms  
      * Promotion  
      * Onboarding  
      * Post analysis report  
    *   
      * Metrics  
      * Data analysis  
      * Support the cultural insights sessions with the quantifiers  
      * Onboarding  
      * Sourcecred params  
    *   
      * Data analysis  
      * Cultural insights  
      * Funds distribution set up

## **Nov 2**

Ongoing work streams:

* Praise backend @ @  
  * Data model with sample data available on the Miro board  
  * Backend work moving forward, multiple endpoints added last week  
    * Creating and renaming praise periods  
    * Fetch quantification details for period  
    * User: filtering, searching  
    * takes another look at bots  
* Praise frontend @ @ @  
  * and have started contributing to the frontend, Yay\!  
  *   
    * Working on praise period detail screen  
    * Have set up front end test harness  
  *   
    * Working on quantification screen  
* SourceCred bots @  
  * Meeting tracker  
    * Bot mostly finished, calendar integration mentioned below needs to be developed though.  
    * Threshold, you need to attend at least 60% of a meeting to get your attendance registered  
    * How do we decide on which meetings to track?  
      * Let the calendar be the judge\!  
      * All meetings in the official TEC calendar are tracked.  
    * Attendance is not everything. Also, start the habit of praising contributions during calls\! Praise .. for writing a killer meeting agenda\!  
  * Twitter tracker  
    *   
      * Most likely we will not use Orbit data to feed SourceCred. That would require us to build a SC plugin from scratch.  
      * Can we use data coming from Orbit instead as data for the analysis post quant?  
      * **Action:** set up an Orbit account to get the tracking started ([REDACTED]\_vi)  
    * Develop our own bot / tracker  
      * If bot can post messages to Discord channel and mention Twitter originator, that data can be used by SC.  
      * How to connect your Twitter account to your Discord account? Open question, see below.  
  * Identities and social media accounts  
    * Once SC and Praise is running, onboarding a new member as a Rewards recipient means having to make up to **seven different verifications** of user accounts \- Telegram, Discord x 2, Discourse, GitHub, Twitter, Ethereum. We have to investigate how to make this process smooth. Is some kind of decentralised centralised registry an option?  
      * **Action:** Invite to separate idea session ()  
      * **Action:** Contact Metagame about myMeta ()  
* Rewards Committee – preparing for the first quant @ @  
  * [REDACTED] nominated members for the Rewards Committee:  
    * @ , @ , @ , @.eth , @ , @ , @ , @ , @ @  
  * Next up, the committee gets together to plan  
* Allocation, distribution and analysis @ @  
  * and will move this work forward with support from and as much as other engagements allow.  
  * Next up, meeting beginning next week

Ideas:

* What if praise can be used as a signal, as a data source to verify users? As described it: *"Praise being something that can be used as a proof of being an actual person that's value aligned?"*  
* **Super interesting\!**

Upcoming:

* Dry run / dress rehearsal

Paused / finished

* Reward System process – from here to first quant post Commons Upgrade  
* Rules of Praise and Quantification

## **Oct 21**

What did you do the last few days?

What will you do in the days ahead?

Anything blocking your progress?

Ongoing:

Rewards Committee – preparing for the first quant @

* Perhaps can assist, [REDACTED] is on vacation

Praise backend @ @

* Datamodel is mostly decided  
* is implementing backend endpoints  
* checks with \- write new bots or keep old?

Praise frontend @ @

* Frontend work moving forward, no blockers  
* keep lead role  
* have time the coming days to invest in frontend dev

SourceCred bots @

* No update

Upcoming:

* Validation, distribution and analysis  
* Dry run / dress rehearsal

Paused / finished

* Reward System process – from here to first quant post Commons Upgrade  
* Rules of Praise and Quantification

## **Oct 14**

Theme of meeting: Weekly standup.

What did you do the last few days?

What will you do in the days ahead?

Anything blocking your progress?

Reward System process – from here to first quant post Commons Upgrade 

* If no negative comments over the weekend we consider the advice process done.

Rewards DAO Committee – preparing for the first quant 

* We can probably re-use parameters from the drops DAO  
* Upcoming:  
  * Nominate and vote for Rewards Committee members  
  * Revisit reward committee proposal and propose changes  
  * Forum post: First quantification parameters  
  * Snapshot vote: Ratify params for the first quant after Commons Upgrade

Rules of Praise and Quantification 

* Let's debate the number sequence we are using for quantifying  
* : We will make those configurable, then we can try different settings.

Praise backend**,** 

*   
  * Begun working with Telegram bot. A bot is running but not connected to the backend yet.  
  * Also started doing unit testing.  
* /:  
  * Defining the data model has taken some time, design almost ready now

Praise frontend**,** 

* , new frontend dev has only been at it for two days  
* : Frontend wireframes mostly done  
* :  
  * Wireframes need to be complemented with info about which persona can access what.  
    * Admin stuff \- hide from non admins  
    * Ongoing quantification \- hide from everyone except assigned quantifier

SourceCred bots 

* We ran out of time unfortunately, let's talk about the bots on Discord.

## **Oct 7**

Theme of meeting: Weekly standup.

What did you do the last few days?

What will you do in the days ahead?

Anything blocking your progress?

Reward System process – from here to first quant post Commons Upgrade 

* Advice process about process is ongoing, see [post at forum](https://forum.tecommons.org/t/outlining-the-rewards-system-process-v2/646)  
* Upcoming: Process description in TEC Gitbook for reference

Rules of Praise and Quantification 

* Forum post about rules are coming any day  
* Later: Rules move to gitbook for reference

Praise backend**,** 

* Authentication layer almost done  
* Next up: quantification periods

Praise frontend 

* Front end dev needed to take over lead role  
* UI authentication layer almost done  
* UI connects with backend, full stack is working  
* Next up: quantification periods

SourceCred bots and config**,** 

* **Ongoing: forks the meeting tracker bot and adjusts to our needs.**

Quant \#1 after commons upgrade

* amends to the [SourceCred Committee proposal](https://forum.tecommons.org/t/sourcecred-committee-proposal/271) to migrate it into the Rewards DAO Committee

## **Okt 1**

**Attending:**

Review and status updates:

Reward System process – from here to first quant post Commons Upgrade 

Rules of Praise and Quantification 

* : Removing the names is maybe not the right choice.  
* Can we add more data using emojis?  
* Allow praising in more than one group  
* Explore slash commands

Choice of backend architecture**?**

Choice of frontend architecture 

SourceCred

* Params and configuration   
* Bots (Twitter and meeting attendance)   
  * Timeout

Wireframes 

* Colors, palettes needed

## **Sep 23**

**Attending:,,,,, ,,,.**

Project roadmap.

Process and architecture discussion.

* SourceCred  
  * I wish i could be here ()  
    * Sourcecred in discord is bad, but for quantifying the actions on github and the forum i think it would add a lot of value.

Identify work streams so that we can work in parallel. A one week sprint?

* Bots  
* Backend  
* Datastore  
* Wireframes / UI specs  
* Design  
* Frontend  
* Rules of Praise  
* Process description  
  * Community influence  
  * Votes  
  * Reward System Committee  
  * Fund requests  
  * Payments

Project structure:

* GitHub setup  
* ZenHub setup

## **Sep 16 \- Notes**

**Attending:,,,,,,,,, ,,** 

described the main drivers for upgrading the praise process.

* Randomize quantifiers  
* Decrease workload, automate some things  
* Async quant work  
* Always up to date analytics  
* Integrating SourceCred and other data streams  
* Make sure the process is transparent  
* DAO votes on parameters

Brief presentation of some potential alternative processes.

Decision to form a work group, a task force\!

Funding comes from ~~CommonsBuild/Iteration0~~. Edit: Funding source remains TBC, writes product brief and budget.

Team:

*   
*   
*   
*   
*   
*   
* 

Next steps:

* Setup team structure:  
  * GitHub  
  * ZenHub backlog  
  * Discord channel setup  
  * TEC advice process needed?  
  * Calendar invite for weekly sync  
* Investigate:  
  * Is it possible to integrate with SourceCred or would it become to messy / technically complicated? ()  
* First workgroup meeting, 23 September 16:00 CET

## **Sep 16 \- Invite**

Let's get together and discuss how we make the Reward System proposal become a reality in the near- to midterm\! We need a working Reward System in place as close in time as possible to the commons upgrade. Do we integrate SourceCred with the praise system, integrate the praise system with SourceCred, build something from scratch or make do with spreadsheets, gaff tape and a better documented process?

Ideally we would like to create something that solves our needs \- better analytics and transparency among other things \- and is "product" enough to be reused by other communities without too much of an effort.

Let's look at the process from praise to payment and try to identify all moving parts, who does what, etc.

See Miro – [Reward System Process](https://miro.com/app/board/o9J_lyTkWjY=/)

This is a separate track from the more long term work done by the Governauts Reward System Research group. The findings from that work might be implemented in future versions of the process.

🏘  We meet on Discord in the [TEC \- Community Hall](https://discord.gg/Kdq9dczB)

## **Sep 8**

, 

We did a first process modelling, from praise to token distribution. See Miro board for details: [https://miro.com/app/board/o9J\_lyTkWjY=/](https://miro.com/app/board/o9J_lyTkWjY=/).

Before we develop anything we would like to do one or ideally two dry runs of the process. Do we have time to do this before commons upgrade? Paper prototypes sort or.

Next up:

Do a similar high level session in a slightly larger group. Discuss and refine the process.

Identify key technical as well as non technical components / functions

Assess roles and availability

Discuss and set roadmap

Who to invite?

… who else?

