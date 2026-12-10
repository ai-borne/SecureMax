import { LandingHeader } from '@/components/landing/LandingHeader';
import { HeroSection } from '@/components/landing/HeroSection';
import { GapSection } from '@/components/landing/GapSection';
import { ThreatScenarios } from '@/components/landing/ThreatScenarios';
import { WhyRaivan } from '@/components/landing/WhyRaivan';
import { HowItWorks } from '@/components/landing/HowItWorks';
import { EngagementsSection } from '@/components/landing/EngagementsSection';
import { TrustSignals } from '@/components/landing/TrustSignals';
import { FAQSection } from '@/components/landing/FAQSection';
import { ClosingSection } from '@/components/landing/ClosingSection';
import { StickySelfCheckBar } from '@/components/landing/StickySelfCheckBar';
import { LANDING_STORY_STYLES as S } from '@/config/colors';

/**
 * Homepage in the RAIVAN brief's order and look (N21 story, N22 redesign):
 * one light brand look with charcoal bookends, independent of OS dark mode.
 */
export default function LandingPage() {
  return (
    <div className={S.page}>
      <LandingHeader />
      <main>
        <HeroSection />
        <GapSection />
        <ThreatScenarios />
        <WhyRaivan />
        <HowItWorks />
        <EngagementsSection />
        <TrustSignals />
        <FAQSection />
        <ClosingSection />
      </main>
      <StickySelfCheckBar />
    </div>
  );
}
