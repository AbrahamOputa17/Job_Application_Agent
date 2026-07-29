from dataclasses import dataclass, field
from typing import List


@dataclass
class Experience:

    company: str

    title: str

    duration: str

    description: str


@dataclass
class Project:

    name: str

    technologies: List[str]

    description: str


@dataclass
class Education:

    school: str

    degree: str

    year: str


@dataclass
class Certification:

    name: str

    issuer: str


@dataclass
class ResumeData:

    name: str

    email: str

    phone: str

    skills: List[str] = field(default_factory=list)

    experience: List[Experience] = field(default_factory=list)

    projects: List[Project] = field(default_factory=list)

    education: List[Education] = field(default_factory=list)

    certifications: List[Certification] = field(default_factory=list)