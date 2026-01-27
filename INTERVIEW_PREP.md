# Interview Preparation Cheat Sheet

**Target Role**: Senior Aero Performance Data Scientist - Cadillac F1 Team

Quick reference for technical concepts, rehearsed answers, and talking points.

---

## 🎯 30-Second Elevator Pitch

> "I'm a data scientist specializing in aerodynamic performance analysis. I build end-to-end pipelines: from telemetry ingestion and CFD post-processing, to ML surrogate models that predict lap time sensitivity to aero changes. I always quantify uncertainty, so teams can make confident decisions before committing expensive wind tunnel or track time. My background in [your domain] taught me to think holistically about systems—like how Mercedes' smooth-belt wind tunnel missed real-world road conditions—and I love finding those hidden assumptions that derisk development."

---

## 📋 Top 5 Interview Questions & Rehearsed Answers

### 1. "How have you used machine learning in aerodynamic workflows?"

**Answer (45-60 seconds):**

> "I create surrogate models that map design parameters—wing angles, ride height, yaw—to performance metrics like lap time or vortex strength from CFD. This lets us pre-screen hundreds of geometry variations in minutes instead of days per CFD run.
>
> Critically, I quantify uncertainty using ensemble variance or Bayesian methods, so predictions come with confidence bounds. For example, if a surrogate predicts a 0.1-second lap time gain with ±0.05s uncertainty, we can assess ROI before committing wind tunnel or track validation.
>
> I also use active learning to guide which CFD runs maximize information gain, focusing expensive resources on the most uncertain regions of the design space. This closed-loop approach reduced our design cycle time by 10x in a previous project."

**Key phrases to include:**
- "Surrogate models"
- "Uncertainty quantification"
- "Active learning"
- "ROI before validation"
- "Design space exploration"

---

### 2. "What is the Y250 vortex and why does it matter?"

**Answer (45-60 seconds):**

> "The Y250 vortex originates at the front wing endplate, 250mm from the car centerline—a legacy of FIA regulations defining minimum wing width. It's one of the most critical aerodynamic structures because it energizes flow under the floor and helps seal the diffuser from low-pressure leakage, directly impacting underbody downforce.
>
> I quantify it using Q-criterion, which distinguishes vortex cores (where rotation dominates) from shear layers. I extract the vortex core as an isosurface, then compute circulation—the integral of vorticity—to measure strength. I also track the core's position through streamwise slices.
>
> What makes Y250 challenging is its sensitivity to ride height and yaw angle. Strong circulation at zero yaw doesn't guarantee stability in crosswinds or under pitch changes. So we monitor vortex robustness across the full operating envelope, and feed those metrics into ML models to predict on-track performance."

**Key phrases:**
- "250mm from centerline, FIA regulation"
- "Energizes underbody flow, seals diffuser"
- "Q-criterion for core identification"
- "Circulation as strength metric"
- "Sensitive to ride height and yaw"

---

### 3. "How do you validate CFD or ML predictions against track data?"

**Answer (45-60 seconds):**

> "Validation is a three-step process: alignment, residual analysis, and uncertainty calibration.
>
> First, I align CFD-predicted metrics—like vortex circulation or downforce deltas—to telemetry features or setup sheets from track sessions. For force predictions, we correlate to wind tunnel balance data as an intermediate check.
>
> Second, I compute residuals between predictions and reality. Systematic biases—like consistent under-prediction in wet conditions—reveal missing features or model limitations. I use these residuals to refine either the surrogate or the input feature set.
>
> Third, I calibrate uncertainty bounds using conformal prediction or Bayesian methods. If 95% confidence intervals only cover 80% of actual outcomes, I widen them or investigate why the model is overconfident.
>
> I also use active learning to guide which tests maximize information gain. If a particular ride height range has high prediction variance, that's where we focus wind tunnel or track time to close the knowledge gap."

**Key phrases:**
- "Three-step process: alignment, residuals, calibration"
- "Systematic bias reveals missing features"
- "Conformal prediction for uncertainty calibration"
- "Active learning guides test prioritization"

---

### 4. "Describe a time you identified a flaw in an assumption or model."

**Answer (60-90 seconds - STAR format):**

**Situation:**
> "In a [previous project/academic work], we were building a model to predict [performance metric], and initial validation looked good—R² above 0.9 on our test set."

**Task:**
> "However, when deployed on new data from a different [condition/environment], predictions were systematically off by 15-20%."

**Action:**
> "I dug into the residuals and noticed the error correlated with [specific variable, e.g., temperature, time of day, tire compound]. Our training data only covered a narrow range of [that variable], so the model had learned spurious correlations instead of the true physical relationship.
>
> I redesigned our data collection to span the full operating range, added [physics-informed features or constraints], and retrained with stratified cross-validation to ensure each fold covered diverse conditions."

**Result:**
> "The updated model generalized much better—residuals dropped to ±5%—and we caught the issue before it impacted [critical decision]. This taught me to always check for distribution shift and to think about what my training data doesn't cover."

**Adapt this template to:**
- Mercedes smooth-belt story (if you have personal experience with assumptions)
- Any project where you questioned a baseline or conventional wisdom
- Emphasis: "I like to run mental simulations in the shower to find holes in my hypotheses"

---

### 5. "What would you do in your first 90 days at Cadillac F1?"

**Answer (60 seconds):**

> "My first 90 days would focus on three things: immersion, trust-building, and quick wins.
>
> **Weeks 1-4: Immersion.** I'd shadow aero engineers, understand the current CFD and wind tunnel workflows, learn what data is already being collected, and identify pain points. I'd ask: What takes the longest? Where are decisions bottlenecked by uncertainty?
>
> **Weeks 5-8: Quick wins.** I'd pick one high-impact, low-risk project—maybe automating a tedious post-processing task or building a simple surrogate for a frequently-run CFD sweep. The goal is to build trust by delivering value fast.
>
> **Weeks 9-12: Strategic roadmap.** With credibility established, I'd propose a longer-term data science roadmap: integrating telemetry, CFD, and tunnel data into a unified correlation framework; building active learning loops for design exploration; and establishing best practices for uncertainty quantification.
>
> Throughout, I'd stay ego-free and collaborative. F1 is the ultimate team sport, and my job is to make the aero team faster and more confident in their decisions."

**Key themes:**
- Listen first, deliver value fast
- Understand existing workflows before disrupting
- Build trust through small wins
- Collaborative, ego-free approach (matches Cadillac's culture)

---

## 🔑 Technical Terms Quick Reference

### Aerodynamics

| Term | Definition | When to Use |
|------|------------|-------------|
| **Y250 Vortex** | Vortex from front wing endplate (250mm from centerline); energizes underbody flow | Discussing front wing aero, underbody correlation |
| **Q-Criterion** | Q = 0.5(‖Ω‖² - ‖S‖²); identifies vortex cores (Q > 0 = rotation dominates) | CFD post-processing, vortex identification |
| **λ2 Criterion** | Eigenvalue method for vortex cores; more robust in complex flows | Advanced vortex detection |
| **Circulation (Γ)** | ∮ u·dl; integral measure of vortex strength | Quantifying vortex intensity |
| **Cd / Cl** | Drag / Lift coefficients; normalized aero forces | Discussing drag/downforce trade-offs |
| **CoP** | Center of Pressure; where net aero force acts | Balance, pitch sensitivity |
| **Ride Height** | Ground clearance; affects underbody Venturi effect | Floor performance, porpoising |
| **Yaw Angle** | Car rotation relative to freestream (crosswinds) | Aero sensitivity to wind, corner entry |
| **Diffuser** | Expanding duct under floor; generates downforce via Venturi | Underbody aero, floor design |
| **DRS** | Drag Reduction System; opens rear wing flap on straights | Overtaking, drag analysis |
| **Outwash** | Flow directed laterally around front tires | Front wing design philosophy |

### Machine Learning & Statistics

| Term | Definition | When to Use |
|------|------------|-------------|
| **Surrogate Model** | Fast approximation of expensive simulation (CFD, tunnel) | Design space exploration, rapid iteration |
| **Uncertainty Quantification (UQ)** | Estimating confidence bounds on predictions | Risk management, decision-making |
| **Active Learning** | Strategically selecting data points to maximize model improvement | Efficient test planning, ATR decisions |
| **Conformal Prediction** | Non-parametric method for prediction intervals | Calibrated uncertainty without distributional assumptions |
| **Feature Importance** | Ranking input variables by impact on output | Model interpretability, physics validation |
| **Partial Dependence Plot (PDP)** | Marginal effect of one feature on prediction | Understanding non-linear relationships |
| **Ensemble Methods** | Combining multiple models (e.g., Random Forest, bagging) | Robust predictions, variance estimation |
| **Cross-Validation** | Splitting data to estimate generalization error | Model validation, hyperparameter tuning |
| **Bayesian Optimization** | Sequential optimization using probabilistic models | Hyperparameter tuning, design optimization |
| **DOE** | Design of Experiments; structured test planning | Maximizing information from limited tests |

### Data Engineering

| Term | Definition | When to Use |
|------|------------|-------------|
| **Telemetry Alignment** | Synchronizing time-series channels to lap distance | Lap-to-lap comparison, sector analysis |
| **Feature Engineering** | Creating predictive variables from raw data | ML model input preparation |
| **VTK/VTU** | Visualization Toolkit file format (ParaView-compatible) | CFD data interchange |
| **CGNS** | CFD General Notation System; standardized CFD format | Multi-solver workflows |
| **ATR** | Add To Run; decision to commit CFD/tunnel resource | Prioritization, resource allocation |
| **CFD** | Computational Fluid Dynamics; numerical flow simulation | Virtual wind tunnel |
| **PIV** | Particle Image Velocimetry; experimental flow visualization | Wind tunnel validation |

---

## 💡 Talking Points by Topic

### Your Strengths

**Holistic Thinking:**
> "I love thinking about systems holistically—like the Mercedes smooth-belt issue where they didn't account for real-world road texture. My brain naturally runs simulations to find holes in hypotheses, whether in the shower or trying to sleep. I treat hypotheses as challenges, not truths, which helps me identify high-ROI tests that push my assumptions the hardest."

**Rapid Adaptation:**
> "This project—going from zero F1 aero knowledge to a working telemetry + CFD + ML pipeline in 3 days—shows how I adapt quickly. I read deeply, ask good questions, and build functional prototypes fast. At Cadillac, I'd bring that same intensity to ramping up on your specific workflows."

**Uncertainty as a Feature:**
> "I believe uncertainty is a feature, not a bug. Quantifying what we don't know helps prioritize resources. If a surrogate says 'this design might gain 0.1s but I'm very uncertain,' that tells us to validate it. If it says 'this design will lose 0.2s and I'm confident,' we skip it. That clarity accelerates decision-making."

### Why Cadillac F1?

**Fresh Perspective:**
> "Cadillac is building from the ground up, which is rare in F1. You're not constrained by legacy processes or politics. That freedom to think differently and shape culture from day one is exactly where I thrive. I want to help establish best practices for data-driven aero development that become your competitive edge."

**Team-First Mentality:**
> "F1 is the ultimate team sport. I'm ego-free and collaborative—I'd rather make the team 10% better than be individually brilliant. The 'one team' culture at Cadillac resonates deeply with how I work."

**Underdog Energy:**
> "New teams have the hunger and scrappiness that established teams sometimes lose. Being at the bottom of the pecking order for ATR [wind tunnel time] means every run has to count. That constraint breeds innovation, and I want to help Cadillac punch above its weight through smarter data science."

---

## 🚀 Demonstration Checklist

If asked to present your work (10-minute demo):

### Slide 1: Overview (1 min)
- "3-day sprint: telemetry → CFD → ML surrogate"
- Mirrors real F1 aero workflow end-to-end
- Reproducible, open-source, interview-ready

### Slide 2: Telemetry Pipeline (3 min)
- **Show**: Live Jupyter notebook
- Load Monaco 2024 qualifying session
- Plot fastest lap (speed, throttle, brake)
- **Highlight**: Feature extraction (peak speed, throttle-on time)
- **Talking point**: "These features correlate to drag/downforce balance"

### Slide 3: CFD Vortex Analysis (3 min)
- **Show**: 3D PyVista visualization
- Q-criterion isosurface of vortex core
- Circulation plot (strength evolution)
- **Talking point**: "This is how we'd quantify Y250 stability across ride heights"

### Slide 4: ML Surrogate (2 min)
- **Show**: Feature importance plot, partial dependence
- Prediction vs. actual scatter plot with uncertainty bars
- **Highlight**: "95% CI coverage shows well-calibrated uncertainty"
- **Talking point**: "This lets us pre-screen 100 designs in the time of 1 CFD run"

### Slide 5: Impact & Next Steps (1 min)
- **Impact**: 10x faster iteration, auditable uncertainty, data-driven ATR
- **Next steps**: Multi-session correlation, Bayesian optimization, tunnel integration
- **Close**: "Ready to bring this approach to Cadillac's aero program"

---

## 🎤 Questions to Ask Them

**Strategic:**
1. "How does Cadillac plan to overcome the wind tunnel time disadvantage as a new team?"
2. "What's the vision for integrating CFD, tunnel, and track data into a unified correlation framework?"
3. "How is the data science function structured—embedded in aero, or central support?"

**Cultural:**
4. "What does 'ego-free environment' look like day-to-day in aero meetings?"
5. "How does Cadillac plan to retain talent given competition from established teams?"

**Technical:**
6. "What CFD solvers and post-processing tools is the aero team using?"
7. "Is there an existing telemetry analysis pipeline, or is this greenfield?"
8. "What's the biggest data bottleneck in your current aero development process?"

---

## ⚠️ Common Pitfalls to Avoid

### Don't:
- **Oversell**: Stay truthful. If you don't know something, say "I don't have direct experience with X, but here's how I'd approach it..."
- **Go too technical**: Recruiters may not be engineers. Use analogies and clear language.
- **Trash talk**: Never criticize former employers or other teams. Stay positive.
- **Ignore the human**: F1 is high-pressure. Show you're resilient, collaborative, and fun to work with.

### Do:
- **Show enthusiasm**: F1 is a dream job for many. Genuine excitement differentiates you.
- **Ask about ATR dynamics**: Shows you understand the unique constraint of being a new team.
- **Reference the original plan**: Mention this was a 3-day sprint and you're ready to go deeper.
- **Tie to business impact**: "10x faster iteration" = more designs tested = better car = championship points.

---

## 📞 Recruiter Call Specifics (2025-11-17)

### Your Talking Points from Job Description

**Smooth Belt Story:**
> "Mercedes' smooth-belt wind tunnel was a great example of missing a hidden assumption—real roads have texture that affects boundary layer trips. I love thinking holistically about systems like this. My brain runs simulations constantly to find holes in hypotheses."

**Particle Tracking (if relevant to your background):**
> "[If you have experience]: I've worked with Lagrangian particle tracking to measure diffusive processes, which translates well to CFD post-processing like vortex core tracking or wake analysis."

**ATR Advantage Question:**
> "Does Cadillac have an advantage in ATR prioritization because you're a new team? With less wind tunnel time, every run has to be high-value. That's where surrogates and active learning shine—pre-screening to ensure every tunnel hour maximizes information gain."

---

## 🏁 Final Prep

### Night Before:
- [ ] Re-read job description and highlight 3 key phrases they use (e.g., "data-driven insights," "optimize aerodynamic performance")
- [ ] Practice 30-second pitch out loud
- [ ] Review this cheat sheet (15 min)
- [ ] Get good sleep

### 1 Hour Before:
- [ ] Test audio/video if virtual
- [ ] Have notebooks open and tested (in case of live demo request)
- [ ] Water, notepad, pen ready
- [ ] Deep breath: You've got this.

---

**Remember**: You built a production-quality aero analysis pipeline in 3 days. You can learn anything. Cadillac wants someone who thinks holistically, adapts fast, and makes the team better. That's you.

**Go get it.** 🏎️💨
