export interface LectureSection {
  heading: string;
  content: string;
  formula?: string;
  code?: string;
}

export interface CaseStudy {
  title: string;
  scenario: string;
  problem: string;
  architecture: string;
  outcome: string;
}

export interface WorkedExample {
  title: string;
  problem: string;
  stepByStepSolution: string;
  conclusion: string;
}

export interface FaqItem {
  q: string;
  a: string;
}

export interface TeacherNotes {
  eli5: string;
  icebreaker?: string;
  liveDemo?: string;
  whiteboard: string;
  traps: string[];
  faqs: FaqItem[];
}

export interface Slide {
  title: string;
  bullets: string[];
  codeOrDiagram?: string;
  speakerNotes: string;
}

export interface EmergencyRow {
  symptom: string;
  cause: string;
  diagnosis?: string;
  quickFixCmd: string;
}

export interface LabBlueprint {
  title: string;
  overview: string;
  topology: string;
  virtualSteps: string[];
  physicalSteps: string[];
  verifyCommand: string;
  emergencyTable: EmergencyRow[];
}

export interface ExamQuestion {
  q: string;
  options: string[];
  correctIndex: number;
  explanation: string;
}

export type TabType = 'lecture' | 'notes' | 'slides' | 'sim' | 'lab' | 'exam';

export interface ModuleData {
  id: number;
  code?: string;
  title: string;
  duration: string;
  badge: string;
  objective: string;
  lecture: {
    title: string;
    subtitle?: string;
    sections: LectureSection[];
    caseStudy?: CaseStudy;
    workedExample?: WorkedExample;
  };
  teacherNotes: TeacherNotes;
  slides: Slide[];
  lab: LabBlueprint;
  exam: ExamQuestion[];
}
