# Cryptoeconomics Working Doc

## Goal

**NOTE: This will update with survey feedback.**  
Create a process for the onboarding to the Hatch, which

1. **prioritizes extensibility and modularity**  
2. **unlocks liquidity to drive engagement advancing the TE discipline**  
3. fairly compensates current TEC contributors for their work  
4. aligning incentives for their participation 

## Cryptoeconomic Philosophy \+ Principles

1. **\*\* “I will be rewarded” — **If we can fairly reward people for their work, and give them faith that they will be rewarded without strong guarantees, we can drive more engagement than through funds alone.  
2. **\*\*\* Lazy Governance** — If we can decouple credit allocation from credit uses (rewarding contributors, voting modules, etc.), we can build a modular and extensible cryptoeconomic foundation.  From here we can build modules when we *need* to, *want* to, or are *able* to.  In addition, we can ditch modules that don’t suit TEC, allowing a lower-risk exploration space.  
3. **\* More than Funding**  — If we can build use cases for credit over time (governance, community access, NFTs, etc.), we can reduce the amount of funds being requested from the bonding curve.

## How to do it

**Identify and unlock multiple forms of liquidity for multiple stakeholder needs by transitioning praise into a robust and extensible credit system.**

1. Provides a rough accounting of contributions  
2. Establishes a foundation for future cryptoeconomic modules / incentive systems to be built on  
3. incentivize stakeholders to contribute without incentive systems implemented yet

## Scenario 1 — Cred Fed

Each week/month credit is minted for contributors.  Current stakeholders/credit holders get to dish out praise / credit based on who they think deserves it, which is used to allocate minted credit.

- Maybe it starts with core contributors getting voting shares to allocate credit to people (quadratic), and once people get a certain amount of cred, they can also become minters of this cred.  People who get cred can then decide to redeem it or not.  **This puts less stress on funding because people can get value non-financially, and generates more liquidity for the TE community.**  
1. **SYSTEM VARIABLE: Quadratic vs. Non-quadratic voting**  
2. **SYSTEM VARIABLE: Equal or weighted allocation?**  
3. **SYSTEM VARIABLE: Minimum credit issuance tier?**  
4. **SYSTEM VARIABLE: Timespan between credit issuance?**  

## Questions

1. How does praise work now?  
2. What are the biggest problems with praise?  
3. What changes do we need to make in the praise system for the TEC?  
4. How do we simplify praise to avoid manual impact hour calculations, while still being a fair accounting system?  
5. What new options could we generate for praise in the onboarding process?

## Script from the Presentation

1. TE Credit: The Ultimate Abstraction **ELI (\~4 min)**  
   1. First, we’d like to talk about the role of both formal and informal credit in the TE ecosystem.  Note that we use credit as a shorthand for community credit.    
   2. Community credit is a powerful driver of action, even without well defined ways to redeem it.  In any community there is an informal accounting of who does what.  When we see someone going above and beyond for their community, we might remember that, and treat them to a higher status.  On the other hand, we may avoid freeriding behavior at the risk of bad reputation, which one might think of as deduction of credit.  If the mere expectation of reward in the form of honor can send people to risk their lives going to war, we clearly have evidence that potential, and even non-token, liquidity can drive people to tremendous ends—and we believe that some form of credit accounting would help make the TE Commons more extensible, modular, and antifragile.  
      1. **Why is credit fundamental?**  
         1. It’s also important to note that any cryptoeconomic system attempting to drive behavior implicitly asks two questions:  
            1. **Who to reward or punish?**  
            2. **How to do so?**  
         2. You can think of the first question as **accounting** and the second as **application** of that accounting.  To make this more tangible in the context of DAOs on Ethereum, the first question corresponds to **tokens** stored as **data** on chain, and the second corresponds to **smart** **contracts** that implement mechanisms given the state of these tokens.  
         3. So where am I going with this?  Well, it turns out that if we decouple **credit** from **how credit is used**, or the data from the application of the data—we can build a more resilient foundation for communities, in this case the TE Commons.  
      2. What are the beneficial properties?  
         1. By establishing (as the foundation) a way to account for contributions and tokenize this in the form of “credit”, you’ve built a **foundation from which you can build any cryptoeconomic mechanism over**.  If you’re computer science inclined, you can intuit this as a Turing Machine for cryptoeconomic governance.  
            1. This has a few great properties.  First, you’ve made your system extensible.  If someone has a great idea in 12 months, great, you can build it then.  
            2. With this extensibility comes the property that you don’t need to create a perfect spec on day one.  It doesn’t matter if you’re behind schedule on some voting module, because you can just implement it when you need it, want it, or have the time and resources to build it.  
            3. And maybe most importantly is the property of **decoupling mechanism design from accounting**.  If you have a module for rewarding contributors decoupled from what that’s used for, you can ditch mechanisms or governance modules that don’t work.  This makes the system much more robust to bad design, and also lowers the risk (and barrier to entry) of tinkering and trying new things.  
         2. Unlocks new forms of liquidity  
            1. With a credit system, we can bootstrap new forms of liquidity to drive the TE discipline forwards.  While some stakeholders might enjoy funding, others might enjoy other (less costly) uses of their liquidity.  
               1. This eases funding demand on the bonding curve, which has the second-order effect of giving more access to projects that need it (given that the funds are zero some in some short-term timeframe)  
               2. Allows non-financial “funders” to provide liquidity.  
         3. “I will be rewarded”  
            1. The open ended, permissionless design of mechanisms over a credit system acts also as a possibility for future value.  For instance, I might decide to hold onto credit instead of try to get funds from the reserve pool because I believe there may be better ways to redeem or use it in the future.  
               1. Again, this provides an alternate form of liquidity that eases the strain on the reserve pool.  
            2. **Most importantly**, this “potential value” allows people who have ideas but aren’t granted funds to build anyways with the chance of retrospective reward.  I ***cannot*** state how important this property is.  
      3. Credit in Terms of Value Flows  
         1. Let’s look at how a credit mechanism could fit into our ecosystem value flows.  First, notice how we’ve introduced a new stock “TE Credit”.  Now, the post-hatch weekly commitment positively impacts this stock, which acts at the basis for incentivizing participation.  Note the second order effects.  Earning TE Credit could feed into general enthusiasm, which can drive further commitment (positive feedback loop), lead to more proposals, lead to proposals of higher quality.  Note that this has even further effects, as more quality projects creates a positive feedback loop that pushes the quality of proposal higher as the competition for funding grows.  The increase in higher quality proposals could also increase the desire of stakeholders to fund projects.  
      4. What kinds of mechanisms might we want to build later?  
         1. Custom voting (referendums, etc.) **Eli**  
         2. Agencies **[REDACTED]**  
      5. How to distribute credit?  
         1. You might have noticed we haven’t touched on the most important part...how to actually implement this...The ultimate challenge here is to design a fair way to distribute credit to participants for their work.  
         2. TE already has a credit system in the form of praise, which gives us a great starting point.  Currently, contributors dish praise to each other, which then gets checked each week by [REDACTED] and [REDACTED].  This has worked well, but obviously has scalability limits.   
            1. Each week, they review the data and score how many working hours that is worth, which of course does not scale elegantly as the community grows.  
            2. On top of this, we are relying on experts to steer our credit system, when ideally we’d like the value of the work over time to count.  
            3. For this, you need some **retrospective mechanism**.  
         3. Unfortunately, there is no elegant solution here.  However, we can apply our design principle of allowing ourselves to be lazy about decisions by keeping an account.  In this case, we should keep some accounting of contributions, such that we could deploy a more robust credit system in the future.  This is where the existing praise infrastructure helps tremendously.  We suggest that a next step would be to launch a working group to map the praise system into a post-hatch version.  This would include with users of praise and core stakeholders such as [REDACTED] and [REDACTED].  
         4. **CRED FED — centralized easier to implement**  
            1. While we believe that users of the existing praise system should lead the design of Praise 2.0, we thought we’d share our first sketch of what this type of system might look like, which we call the “Cred Fed” Model  
            2. Here we imagine a voting mechanism where community members with at least N credit get to vote quadratically on how to delegate credit to other community members.  
            3. For those who aren’t familiar with quadratic voting, the cost of a vote increases with the number of votes cast for a certain outcome.  So, for example, if I wanted to cast all my praise to Dulce, my 100th vote would cost quadratically more than the first vote.  This helps voters reward multiple stakeholders.  
            4. (IGNORE) An interesting design decision is whether to allow negative vote casting.  It’s not strictly necessary, since minting credit regularly would dilute those who aren’t being rewarded credit.  
            5. Another question is whether to allow voters to reward non-community members.  In this case, we could reward those contributing to the Token Engineering discipline, and attract them to the TE community itself.  This of course could have many positive second order effects from the cross-pollination that would emerge from a new relationship.  
            6. Please note that this is intended merely for brainstorming purposes.  There is no need to rush into a design, and more formal research into the praise process would be needed.  We think of this just as a way to help people get an idea of what could be.

