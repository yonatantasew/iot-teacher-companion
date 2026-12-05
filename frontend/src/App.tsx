import React, { useState, useEffect } from 'react';
import { curriculum_data } from '@/data/curriculum';
import type { ModuleData } from '@/types/curriculum';
import type { TabKey } from '@/components/layout/TabNav';
import { Header } from '@/components/layout/Header';
import { Sidebar } from '@/components/layout/Sidebar';
import { ModuleHeader } from '@/components/layout/ModuleHeader';
import { TabNav } from '@/components/layout/TabNav';

import { MasterLectureView } from '@/components/tabs/MasterLectureView';
import { TeacherNotesView } from '@/components/tabs/TeacherNotesView';
import { SimulatorView } from '@/components/tabs/SimulatorView';
import { SlidesView } from '@/components/tabs/SlidesView';
import { LabBlueprintView } from '@/components/tabs/LabBlueprintView';
import { QualificationExamView } from '@/components/tabs/QualificationExamView';
import { ProjectorModal } from '@/components/tabs/ProjectorModal';
import { ServicesModal } from '@/components/services/ServicesModal';

export const App: React.FC = () => {
  const [activeModuleId, setActiveModuleId] = useState<number>(0);
  const [activeTab, setActiveTab] = useState<TabKey>('lecture');
  const [currentSlideIdx, setCurrentSlideIdx] = useState<number>(0);
  const [isServicesOpen, setIsServicesOpen] = useState<boolean>(false);
  const [passedExams, setPassedExams] = useState<number[]>(() => {
    try {
      const saved = localStorage.getItem('iot_academy_passed_exams');
      return saved ? JSON.parse(saved) : [];
    } catch {
      return [];
    }
  });

  const [isProjectorOpen, setIsProjectorOpen] = useState<boolean>(false);

  // Sync passed exams to localStorage
  useEffect(() => {
    try {
      localStorage.setItem('iot_academy_passed_exams', JSON.stringify(passedExams));
    } catch (e) {
      console.error('Failed to save exam progress', e);
    }
  }, [passedExams]);

  const currentModule: ModuleData =
    curriculum_data.find((m) => m.id === activeModuleId) || curriculum_data[0];

  const handleSelectModule = (id: number) => {
    setActiveModuleId(id);
    setCurrentSlideIdx(0);
  };

  const handleExamPass = (moduleId: number) => {
    if (!passedExams.includes(moduleId)) {
      setPassedExams((prev) => [...prev, moduleId]);
    }
  };

  const handleNextSlide = () => {
    if (currentSlideIdx < currentModule.slides.length - 1) {
      setCurrentSlideIdx((prev) => prev + 1);
    }
  };

  const handlePrevSlide = () => {
    if (currentSlideIdx > 0) {
      setCurrentSlideIdx((prev) => prev - 1);
    }
  };

  const renderActiveTabContent = () => {
    switch (activeTab) {
      case 'lecture':
        return <MasterLectureView module={currentModule} />;
      case 'notes':
        return <TeacherNotesView module={currentModule} />;
      case 'sim':
        return <SimulatorView module={currentModule} />;
      case 'slides':
        return (
          <SlidesView
            module={currentModule}
            currentSlideIdx={currentSlideIdx}
            onNextSlide={handleNextSlide}
            onPrevSlide={handlePrevSlide}
            onLaunchProjector={() => setIsProjectorOpen(true)}
          />
        );
      case 'lab':
        return <LabBlueprintView module={currentModule} />;
      case 'exam':
        return (
          <QualificationExamView
            module={currentModule}
            isCertified={passedExams.includes(currentModule.id)}
            onPassExam={handleExamPass}
          />
        );
      default:
        return <MasterLectureView module={currentModule} />;
    }
  };

  return (
    <div className="min-h-screen bg-zinc-950 text-zinc-100 flex flex-col font-sans selection:bg-cyan-500/30 selection:text-cyan-200">
      {/* Top Application Header */}
      <Header
        certifiedCount={passedExams.length}
        totalModules={curriculum_data.length}
        onOpenServices={() => setIsServicesOpen(true)}
      />

      {/* Main Workspace */}
      <div className="flex-1 flex flex-col lg:flex-row overflow-hidden">
        {/* Left Sidebar Navigation */}
        <Sidebar
          modules={curriculum_data}
          currentModuleId={activeModuleId}
          passedExams={new Set(passedExams)}
          onSelectModule={handleSelectModule}
        />

        {/* Center / Right Content Canvas */}
        <main className="flex-1 overflow-y-auto px-4 md:px-8 py-6 max-w-7xl mx-auto w-full space-y-6">
          {/* Module Banner & Action Bar */}
          <ModuleHeader
            module={currentModule}
            isCertified={passedExams.includes(currentModule.id)}
            onLaunchProjector={() => setIsProjectorOpen(true)}
            onTakeExam={() => setActiveTab('exam')}
          />

          {/* 6 Core Feature Tabs */}
          <TabNav
            currentTab={activeTab}
            onSelectTab={setActiveTab}
          />

          {/* Active Tab View */}
          <div className="pb-12">
            {renderActiveTabContent()}
          </div>
        </main>
      </div>

      {/* Full-screen Accessible Projector Modal */}
      <ProjectorModal
        slides={currentModule.slides}
        currentSlideIdx={currentSlideIdx}
        moduleTitle={currentModule.title}
        moduleId={currentModule.id}
        isOpen={isProjectorOpen}
        onClose={() => setIsProjectorOpen(false)}
        onNext={handleNextSlide}
        onPrev={handlePrevSlide}
      />

      {/* Multi-Tier Services Manager Modal */}
      <ServicesModal
        isOpen={isServicesOpen}
        onClose={() => setIsServicesOpen(false)}
      />
    </div>
  );
};

export default App;
