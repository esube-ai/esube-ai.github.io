#!/usr/bin/env python3
"""Writes site.json and SOURCES.md for esube.fyi from verified Phase 1 facts plus the owner's LinkedIn."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
D = "https://doi.org/"
LI = "https://www.linkedin.com/in/esube"
CVP = "https://esube.github.io/cv/cv"
IQT1 = "https://www.iqt.org/library/text-extraction-via-optical-character-recognition"
IQT2 = "https://www.iqt.org/library/solving-ais-bottlenecks---the-critical-role-of-physical-and-software-layers"
IQT3 = "https://www.iqt.org/library/whats-next-world-models-and-their-importance-in-physical-ai"
OA = "https://api.openalex.org/authors?search=Esubalew%20Bekele"
NCF = "https://archive.cryptologicfoundation.org/community/conferences/convene/dec-2025-ai-agenda-speakers.html"
MX = "https://medicalxpress.com/news/2013-03-humanoid-robot-children-autism.pdf"
XB = "https://executivebiz.com/2024/07/esube-bekele-named-vice-president-of-technology-at-in-q-tel"
RASL = "https://lab.vanderbilt.edu/rasl/past-research/vr-system-for-improving-social-skills-in-teenagers-with-autism"

J, C, B, T, A, I = "Journal", "Conference", "Book chapter", "Thesis", "Abstract", "IQT article"
P = [  # (year, kind, title, authors, venue, link)
 (2026, I, "What's Next: World Models and Their Importance in Physical AI", "Esube Bekele, Natalie Golota, Kevin Schaeffer", "IQT Library, February 25, 2026", IQT3),
 (2024, I, "Why AI Needs a New Digital Infrastructure", "Rita Waite, Esube Bekele, Abi Sivananthan", "IQT Library, December 12, 2024", "https://www.iqt.org/library/why-ai-infrastructure-needs-a-new-digital-infrastructure"),
 (2021, I, "On Our Mind: MLOps", "Esube Bekele, Morgan Mahlock", "IQT Library, May 17, 2021", "https://www.iqt.org/library/on-our-mind-mlops"),
 (2025, I, "Solving AI's Bottlenecks – The Critical Role of Physical and Software Layers", "Rita Waite, Esube Bekele, Abi Sivananthan", "IQT Library, January 9, 2025", IQT2),
 (2021, I, "Text Extraction via Optical Character Recognition", "Esube Bekele, Rishi Ratan", "IQT Library, July 15, 2021", IQT1),
 (2019, J, "Decoupling of spontaneous facial mimicry from emotion recognition in schizophrenia", "Torregrossa LJ, Bian D, Wade J, Adery LH, Ichinose M, Nichols H, Bekele E, Sarkar N, Park S", "Psychiatry Research 275:169-176", D + "10.1016/j.psychres.2019.03.035"),
 (2019, C, "The Deeper, the Better: Analysis of Person Attributes Recognition", "Bekele E, Lawson W", "IEEE FG 2019, pp. 1-8", D + "10.1109/fg.2019.8756526"),
 (2019, A, "Lost in Translation: Adequate Facial Mimicry Yields Incorrect Emotion Recognition in Schizophrenia", "Torregrossa L, Bian D, Wade J, Adery LH, Ichinose M, Nichols H, Bekele E, Sarkar N, Park S", "Schizophrenia Bulletin 45(Suppl 2):S299", D + "10.1093/schbul/sbz018.532"),
 (2018, J, "The acceptability and feasibility of a novel virtual reality based social skills training game for schizophrenia: Preliminary findings", "Adery LH, Ichinose M, Torregrossa LJ, Wade J, Nichols H, Bekele E, Bian D, Gizdic A, Granholm E, Sarkar N, Park S", "Psychiatry Research 270:496-502", D + "10.1016/j.psychres.2018.10.014"),
 (2018, J, "Extraction of Emotional Information via Visual Scanning Patterns: A Feasibility Study of Participants with Schizophrenia and Neurotypical Individuals", "Wade J, Nichols HS, Ichinose M, Bian D, Bekele E, Snodgress M, Amat AZ, Granholm E, Park S, Sarkar N", "ACM Transactions on Accessible Computing 11(4):1-20", D + "10.1145/3282434"),
 (2018, C, "Implementing a Robust Explanatory Bias in a Person Re-identification Network", "Bekele E, Lawson WE, Horne Z, Khemlani S", "IEEE/CVF CVPR Workshops 2018", D + "10.1109/cvprw.2018.00291"),
 (2017, J, "Design of a Virtual Reality System for Affect Analysis in Facial Expressions (VR-SAAFE); Application to Schizophrenia", "Bekele E, Bian D, Peterman J, Park S, Sarkar N", "IEEE Transactions on Neural Systems and Rehabilitation Engineering 25(6):739-749", D + "10.1109/tnsre.2016.2591556"),
 (2017, J, "Human modeling for human–robot collaboration", "Hiatt LM, Narber C, Bekele E, Khemlani SS, Trafton JG", "International Journal of Robotics Research 36(5-7):580-596", D + "10.1177/0278364917690592"),
 (2017, C, "Multi-attribute Residual Network (MAResNet) for Soft-Biometrics Recognition in Surveillance Scenarios", "Bekele E, Narber C, Lawson W", "IEEE FG 2017, pp. 386-393", D + "10.1109/fg.2017.55"),
 (2017, C, "Finding Anomalies with Generative Adversarial Networks for a Patrolbot", "Lawson W, Bekele E, Sullivan K", "IEEE CVPR Workshops 2017, pp. 484-485", D + "10.1109/cvprw.2017.68"),
 (2017, C, "EEG analysis of facial affect recognition process of individuals with ASD performance prediction leveraging social context", "Fan J, Bekele E, Warren Z, Sarkar N", "ACII Workshops and Demos 2017, pp. 38-43", D + "10.1109/aciiw.2017.8272583"),
 (2017, B, "The impact of robots on children with autism spectrum disorder", "Zheng Z, Bekele E, Swanson A, Weitlauf A, Warren Z, Sarkar N", "In Autism Imaging and Devices, CRC Press", D + "10.1201/9781315371375-20"),
 (2016, C, "Multimodal adaptive social interaction in virtual environment (MASI-VR) for children with Autism spectrum disorders (ASD)", "Bekele E, Wade J, Bian D, Fan J, Swanson A, Warren Z, Sarkar N", "IEEE Virtual Reality 2016, pp. 121-130", D + "10.1109/vr.2016.7504695"),
 (2016, C, "Touch recognition and learning from demonstration (LfD) for collaborative human-robot firefighting teams", "Lawson W, Sullivan K, Narber C, Bekele E, Hiatt LM", "IEEE RO-MAN 2016, pp. 994-999", D + "10.1109/roman.2016.7745230"),
 (2016, C, "Automated Surveillance from a Mobile Robot", "Lawson W, Sullivan K, Bekele E, Hiatt LM, Goring R, Trafton JG", "AAAI Fall Symposium technical report, 2016", "https://dblp.uni-trier.de/db/conf/aaaifs/aaaifs2016.html#LawsonSBHGT16"),
 (2015, T, "Intelligent Systems for Autism Spectrum Disorders and Schizophrenia Intervention – Design, Development and User Studies", "Esube Tamirat Bekele", "Doctoral dissertation, Vanderbilt University", "https://ir.vanderbilt.edu/handle/1803/14764"),
 (2015, J, "Can Robotic Interaction Improve Joint Attention Skills?", "Warren ZE, Zheng Z, Swanson AR, Bekele E, Zhang L, Crittendon JA, Weitlauf AS, Sarkar N", "Journal of Autism and Developmental Disorders 45(11):3726-3734", D + "10.1007/s10803-013-1918-4"),
 (2015, J, "A Physiologically Informed Virtual Reality Based Social Communication System for Individuals with Autism", "Lahiri U, Bekele E, Dohrmann E, Warren Z, Sarkar N", "Journal of Autism and Developmental Disorders 45(4):919-931", D + "10.1007/s10803-014-2240-5"),
 (2015, J, "Complexities of emotional responses to social and non-social affective stimuli in schizophrenia", "Peterman JS, Bekele E, Bian D, Sarkar N, Park S", "Frontiers in Psychology 6:320", D + "10.3389/fpsyg.2015.00320"),
 (2015, C, "Design and implementation of an instrumented cane for gait recognition", "Wade J, Beccani M, Myszka A, Bekele E, Valdastri P, Flemming P, de Riesthal M, Withrow T, Sarkar N", "IEEE ICRA 2015, pp. 5904-5909", D + "10.1109/icra.2015.7140026"),
 (2014, J, "Pilot clinical application of an adaptive robotic system for young children with autism", "Bekele E, Crittendon JA, Swanson A, Sarkar N, Warren ZE", "Autism 18(5):598-608", D + "10.1177/1362361313479454"),
 (2014, J, "Assessing the Utility of a Virtual Environment for Enhancing Facial Affect Recognition in Adolescents with Autism", "Bekele E, Crittendon J, Zheng Z, Swanson A, Weitlauf A, Warren Z, Sarkar N", "Journal of Autism and Developmental Disorders 44(7):1641-1650", D + "10.1007/s10803-014-2035-8"),
 (2014, C, "Responses during Facial Emotional Expression Recognition Tasks Using Virtual Reality and Static IAPS Pictures for Adults with Schizophrenia", "Bekele E, Bian D, Zheng Z, Peterman J, Park S, Sarkar N", "Lecture Notes in Computer Science, pp. 225-235", D + "10.1007/978-3-319-07464-1_21"),
 (2014, C, "Multimodal Interfaces and Sensory Fusion in VR for Social Interactions", "Bekele E, Wade J, Bian D, Zhang L, Zheng Z, Swanson A, Sarkar M, Warren Z, Sarkar N", "Lecture Notes in Computer Science, pp. 14-24", D + "10.1007/978-3-319-07458-0_2"),
 (2014, B, "Psychophysiological Feedback for Adaptive Human–Robot Interaction (HRI)", "Bekele E, Sarkar N", "In Advances in Physiological Computing, Springer, pp. 141-167", D + "10.1007/978-1-4471-6392-3_7"),
 (2014, B, "Adaptive virtual reality and its application in autism therapy", "Bekele E, Lahiri U, Welch KC, Sarkar N", "In Virtual Reality: Technologies, Medical Applications and Challenges, Nova Science Publishers", "http://repository.iitgn.ac.in/handle/123456789/2384"),
 (2013, J, "Design of a Virtual Reality Based Adaptive Response Technology for Children With Autism", "Lahiri U, Bekele E, Dohrmann E, Warren Z, Sarkar N", "IEEE Transactions on Neural Systems and Rehabilitation Engineering 21(1):55-64", D + "10.1109/tnsre.2012.2218618"),
 (2013, J, "A Step Towards Developing Adaptive Robot-Mediated Intervention Architecture (ARIA) for Children With Autism", "Bekele ET, Lahiri U, Swanson AR, Crittendon JA, Warren ZE, Sarkar N", "IEEE Transactions on Neural Systems and Rehabilitation Engineering 21(2):289-299", D + "10.1109/TNSRE.2012.2230188"),
 (2013, J, "Understanding How Adolescents with Autism Respond to Facial Expressions in Virtual Reality Environments", "Bekele E, Zheng Z, Swanson A, Crittendon J, Warren Z, Sarkar N", "IEEE Transactions on Visualization and Computer Graphics 19(4):711-720", D + "10.1109/tvcg.2013.42"),
 (2013, C, "A Novel Virtual Reality Driving Environment for Autism Intervention", "Bian D, Wade JW, Zhang L, Bekele E, Swanson A, Crittendon JA, Sarkar M, Warren Z, Sarkar N", "Lecture Notes in Computer Science, pp. 474-483", D + "10.1007/978-3-642-39191-0_52"),
 (2013, C, "Virtual Reality-Based Facial Expressions Understanding for Teenagers with Autism", "Bekele E, Zheng Z, Swanson A, Davidson J, Warren Z, Sarkar N", "Lecture Notes in Computer Science, pp. 454-463", D + "10.1007/978-3-642-39191-0_50"),
 (2013, C, "A Step towards Adaptive Multimodal Virtual Social Interaction Platform for Children with Autism", "Bekele E, Young M, Zheng Z, Zhang L, Swanson A, Johnston R, Davidson J, Warren Z, Sarkar N", "Lecture Notes in Computer Science, pp. 464-473", D + "10.1007/978-3-642-39191-0_51"),
 (2013, C, "Gesture Recognition Using Commodity RGB-D Sensor for Imitation Learning Platform for Children with Autism", "Bekele E, Bumpus J, Das S, Crittendon J, Warren Z, Sarkar N", "Communications in Computer and Information Science, pp. 197-201", D + "10.1007/978-3-642-39473-7_40"),
 (2013, C, "Impact of robot-mediated interaction system on joint attention skills for children with autism", "Zheng Z, Zhang L, Bekele E, Swanson A, Crittendon JA, Warren Z, Sarkar N", "IEEE ICORR 2013, pp. 1-8", D + "10.1109/icorr.2013.6650408"),
 (2012, C, "Design of a novel virtual reality-based autism intervention system for facial emotional expressions identification", "Bekele E, Zheng Z, Lahiri U, Swanson A, Davidson J, Warren Z, Sarkar N", "ICDVRAT 2012, Laval, France", "https://oneswitch.org.uk/OS-REPOSITORY/MUSEUM/VARIOUS/VR/ICDArchive2021/2012/P/2012_SP03_Bekele_etal.pdf"),
 (2011, C, "Design of a Virtual Reality Based Adaptive Response Technology for Children with Autism Spectrum Disorder", "Lahiri U, Bekele E, Dohrmann E, Warren Z, Sarkar N", "Lecture Notes in Computer Science, pp. 165-174", D + "10.1007/978-3-642-24600-5_20"),
 (2011, C, "Development of a novel robot-mediated adaptive response system for joint attention task for children with autism", "Bekele E, Lahiri U, Davidson J, Warren Z, Sarkar N", "IEEE RO-MAN 2011, pp. 276-281", D + "10.1109/roman.2011.6005270"),
 (2009, T, "Object detection and localization using approximate nearest neighbor search: random tree implementation", "Esubalew Tamirat Bekele", "Master's thesis, Vanderbilt University", "https://ir.vanderbilt.edu/handle/1803/11751"),
]
P += [
 (2017, C, "Learning by Generating Mental Imagery from Limited Labeled Dataset", "Bekele E, Lawson W", "NIPS 2017", ""),
 (2010, C, "Dense Stereo Vision on GPU", "Bekele E, Peters R", "GPU Technology Conference (GTC) 2010", ""),
]
n = lambda k: sum(1 for p in P if p[1] == k)
assert (n(J), n(C), n(B), n(T), n(A), n(I)) == (13, 21, 3, 2, 1, 5), (n(J), n(C), n(B), n(T), n(A), n(I))
pubs = sorted([dict({"year": y, "kind": k, "title": t, "authors": a, "venue": v}, **({"href": l} if l else {"note": "Listed on my CV; no publisher page to link."})) for y, k, t, a, v, l in P], key=lambda d: -d["year"])
def L(title): return next(p[5] for p in P if p[2].startswith(title))

ICLR = [("2024", "5th Workshop on practical ML for limited/low resource settings (PML4LRS)", "https://iclr.cc/virtual/2024/workshop/20580"),
        ("2023", "4th Workshop on practical ML for Developing Countries", "https://iclr.cc/virtual/2023/workshop/12842"),
        ("2022", "3rd Workshop on practical ML for Developing Countries", "https://iclr.cc/virtual/2022/workshop/4561"),
        ("2021", "2nd Workshop on Practical ML for Developing Countries", "https://www.iclr.cc/virtual/2021/workshop/2121"),
        ("2020", "Practical ML for Developing Countries: learning under limited/low resource scenarios", "https://iclr.cc/virtual/2020/workshop/1309")]

PROFILES = [["LinkedIn", LI], ["Google Scholar", "https://scholar.google.com/citations?user=XzrEiFUAAAAJ&hl=en"], ["GitHub", "https://github.com/esube-ai"],
            ["ORCID", "https://orcid.org/0000-0002-3306-4583"], ["ResearchGate", "https://www.researchgate.net/profile/Esube_Bekele"],
            ["Academic Tree", "https://www.academictree.org/etree/tree.php?pid=765276"], ["Publons", "https://publons.com/author/1521761/esube-bekele"]]

CSIS = "https://www.csis.org/programs/strategy-and-statecraft/current-fellows"
CVPR26 = "https://cvpr.thecvf.com/Conferences/2026/ProgramCommittee"
PML = {y: (t, u) for y, t, u in ICLR}
def pml(y): return {"year": int(y), "title": "Organizer, ICLR Practical ML workshop", "meta": "ICLR %s" % y, "text": "Co-organizer of the %s." % PML[y][0], "href": PML[y][1], "link_label": "ICLR workshop page"}
SERVICE = [
 {"year": 2027, "title": "Area Chair, ICCV 2027", "meta": "ICCV · program committee", "text": "Area chair for the International Conference on Computer Vision, overseeing the review of submitted papers.", "href": "https://iccv.thecvf.com/Conferences/2027", "link_label": "ICCV 2027"},
 {"year": 2026, "title": "Strategy and Statecraft Fellow, CSIS", "meta": "CSIS · 2026 to 2027 cohort", "when": "2026 to 2027", "text": "A fellow of the Strategy and Statecraft Fellowship at the Center for Strategic and International Studies, a year-long program on foreign policy, national security and strategic thought.", "links": [["2026-2027 fellows", CSIS], ["About the fellowship", "https://www.csis.org/programs/strategy-and-statecraft/fellowship"]]},
 {"year": 2026, "title": "Area Chair, CVPR 2026", "meta": "CVPR · program committee", "text": "Area chair for the IEEE/CVF Conference on Computer Vision and Pattern Recognition.", "href": CVPR26, "link_label": "CVPR 2026 program committee"},
 {"year": 2025, "title": "Panel moderator, AI Convening to ACT", "meta": "National Cryptologic Foundation", "when": "December 2025", "text": "Moderated the Agentic AI Startup Panel.", "href": NCF, "link_label": "Agenda"},
 pml("2024"), pml("2023"), pml("2022"),
 {"year": 2021, "title": "Virtual Experience Chair, ICCV 2021", "meta": "ICCV · organizing committee", "text": "Virtual Experience Chair for the International Conference on Computer Vision.", "links": [["ICCV 2021 organizers", "https://iccv2021.thecvf.com/organizers"], ["CSIS fellow biography", CSIS]]},
 pml("2021"),
 {"year": 2020, "title": "Logistics Chair, ICLR 2020", "meta": "ICLR · organizing committee", "text": "ICLR 2020 was planned for Addis Ababa and was held fully online. Timnit Gebru and I served as Logistics Chairs.", "links": [["ICLR 2020 committees", "https://iclr.cc/Conferences/2020/Committees"], ["Gone virtual: lessons from ICLR 2020", "https://iclr-conf.medium.com/gone-virtual-lessons-from-iclr2020-1743ce6164a3"]]},
 pml("2020"),
 {"year": 2020, "title": "Program Committee, NeurIPS Competition Track", "meta": "NeurIPS 2020", "text": "Reviewed and helped select competition proposals.", "href": "https://neurips.cc/Conferences/2020/CompetitionTrack", "link_label": "NeurIPS 2020 Competition Track"},
 {"year": 2020, "title": "Reviewer, NeurIPS 2020", "meta": "NeurIPS", "text": "Reviewer for the conference.", "href": "https://neurips.cc/Conferences/2020/ProgramCommittee", "link_label": "2020 reviewers"},
 {"year": 2019, "title": "Organizer, Black in AI workshop", "meta": "NeurIPS 2019", "text": "An organizer of the Black in AI workshop in Vancouver.", "href": "https://media.neurips.cc/Conferences/NeurIPS2019/DiversityBrochure2019.pdf", "link_label": "NeurIPS 2019 diversity brochure"},
 {"year": 2019, "title": "Reviewer, NeurIPS 2019", "meta": "NeurIPS", "text": "Reviewer for the conference.", "href": "https://neurips.cc/Conferences/2019/Reviewers", "link_label": "2019 reviewers"},
 {"year": 2018, "title": "Workshop Co-Chair, Black in AI", "meta": "NeurIPS 2018", "text": "Co-chaired the Black in AI workshop in Montreal and served on its program committee.", "href": "https://www.blackinai.org/event/2018-black-in-ai-workshop", "link_label": "2018 workshop"},
 {"year": 2018, "title": "Reviewer and meta-reviewer, NeurIPS 2018", "meta": "NeurIPS", "text": "Reviewer and meta-reviewer for the conference.", "href": "https://neurips.cc/Conferences/2018/Reviewers", "link_label": "2018 reviewers"},
 {"year": "Editorial", "title": "Associate Editor-in-Chief, Pattern Recognition", "meta": "Journal · Elsevier", "when": "Past role", "text": "Served as Associate Editor-in-Chief of the Pattern Recognition journal.", "href": CSIS, "link_label": "CSIS fellow biography"},
]

def X(year, when, title, where, text, **kw): return dict({"year": year, "title": title, "meta": when, "when": when, "where": where, "text": text}, **kw)
EXPERIENCE = [
 X(2026, "2026 to 2027", "Strategy and Statecraft Fellow, CSIS", "Center for Strategic and International Studies, Washington, D.C.", "A fellow of the Strategy and Statecraft Fellowship, a year-long program that brings together leaders from business, government and academia on foreign policy, national security and strategic thought.", links=[["2026-2027 fellows", CSIS], ["About the fellowship", "https://www.csis.org/programs/strategy-and-statecraft/fellowship"]]),
 X(2024, "Apr 2024 to present", "Vice President of Technology, IQT (In-Q-Tel)", "Alexandria, Virginia", "Leading core technology areas of applied AI, generative AI, computer vision and related topics."),
 X(2022, "Apr 2022 to Apr 2024", "Senior Technology Architect, IQT (In-Q-Tel)", "IQT (In-Q-Tel)", "Investing and innovating at the intersection of venture capital, technology and national security."),
 X(2021, "Apr 2021 to May 2022", "Technology Architect, IQT (In-Q-Tel)", "Arlington, Virginia", "Technology architect at IQT."),
 X(2019, "Apr 2019 to Apr 2021", "Member of Technical Staff, Computer Vision, IQT (In-Q-Tel)", "Arlington, Virginia", "Member of the technical staff for computer vision at IQT."),
 X(2015, "Dec 2015 to Mar 2019", "National Research Council Fellow, U.S. Naval Research Laboratory", "Washington, D.C.", "Postdoctoral research fellow under the NRC Research Associateship Program, at the laboratory from January 2016. Machine learning and computer vision with Greg Trafton and Wallace Lawson."),
 X(2014, "Jun to Aug 2014", "Summer Research Intern, U.S. Naval Research Laboratory", "Washington, D.C.", "Naval Research Enterprise Internship Program, with Greg Trafton and Wallace Lawson. Touch recognition for a robotic firefighter, using the Octavia robot as a platform."),
 X(2010, "Aug 2010 to Dec 2015", "Research Assistant, Vanderbilt University", "Nashville, Tennessee", "Developed and tested robot-mediated and virtual reality based assistive technology for children with autism; supervised undergraduate and high school interns. Robotics, VR/AR, signal processing and machine learning with Nilanjan Sarkar."),
 X(2009, "Jun 2009 to Aug 2010", "Engineering Intern (Computer Vision Engineer), Universal Robotics Inc.", "Universal Robotics Inc. · part-time", "Vision and robot path planning for automated material handling; particle-filter object tracking and feature-based object recognition."),
 X(2007, "Aug 2007 to Aug 2010", "Teaching Assistant, Vanderbilt University", "Nashville, Tennessee", "Led labs for embedded systems, microcontrollers, image processing and computer vision classes, alongside computer vision and machine learning research with Alan Peters."),
 X(2005, "Aug 2005 to Aug 2007", "Assistant Lecturer, Mekelle University", "Mekelle University", "Taught undergraduate courses and supervised senior projects; Faculty Officer of the Practicum office of the Faculty of Engineering."),
]

def Y(year, title, meta, where, text, when=None, **kw): return dict({"year": year, "title": title, "meta": meta, "where": where, "when": when or str(year), "text": text}, **kw)
HONORS = [
 Y(2026, "Strategy and Statecraft Fellow, CSIS", "Fellowship · 2026 to 2027", "Center for Strategic and International Studies (CSIS)", "A fellow of the Strategy and Statecraft Fellowship, a year-long program on foreign policy, national security and strategic thought.", when="2026 to 2027", links=[["2026-2027 fellows", CSIS]]),
 Y(2015, "National Research Council Research Associateship Program fellowship", "Fellowship · 2015 to 2019", "U.S. Naval Research Laboratory", "A postdoctoral fellowship of the National Research Council Research Associateship Program, held at the U.S. Naval Research Laboratory.", when="2015 to 2019"),
 Y(2015, "Patent: Walking Aid System and Method of Gait Monitoring", "Patent", "Vanderbilt University", "With N. Sarkar, T. Withrow, J. Wade, R. Boyles, A. Myszka and M. Beccani."),
 Y(2015, "3rd place and Competition Master rank, Kaggle", "Award", "Kaggle", "Third place in the Grasp-and-Lift EEG Detection competition with Team HEDJ (Tim Hochberg, Elena Cuoco, Jing Fan and me), and Competition Master rank.", href="https://github.com/esube/EEG-Grasp-Kaggle", link_label="Code on GitHub"),
 Y(2015, "Tennessee TechVenture Challenge", "Competition", "Tennessee TechVenture Challenge", "Pitch of a 6-DOF laparoscopic tool."),
 Y(2014, "Naval Research Enterprise Internship Program (NREIP)", "Internship award", "U.S. Naval Research Laboratory", "Selected for the Naval Research Enterprise Internship Program."),
 Y(2013, "Doctoral Consortium, IEEE Virtual Reality Conference", "Honor", "IEEE Virtual Reality Conference", "Selected for the Doctoral Consortium as a PhD student."),
 Y(2005, "Great Distinction, Bahir Dar University", "Honor", "Bahir Dar University", "Graduated with Great Distinction, ranked 3rd in the Faculty of Engineering."),
]
EDUCATION = [
 Y(2015, "PhD, Electrical Engineering and Computer Science", "Vanderbilt University", "Vanderbilt University, Nashville, Tennessee", "Dissertation issued December 2015: Intelligent Systems for Autism Spectrum Disorders and Schizophrenia Intervention.", when="Aug 2010 to Dec 2015", href="https://ir.vanderbilt.edu/handle/1803/14764", link_label="Dissertation"),
 Y(2009, "MS, Electrical Engineering and Computer Science", "Vanderbilt University", "Vanderbilt University, Nashville, Tennessee", "Thesis: Object detection and localization using approximate nearest neighbor search.", when="Aug 2007 to May 2009", href="https://ir.vanderbilt.edu/handle/1803/11751", link_label="Thesis"),
 Y(2005, "BS, Electrical Engineering", "Bahir Dar University", "Bahir Dar University", "Graduated with Great Distinction.", when="Sep 2000 to Jul 2005"),
]
def K(year, term, title, code, who): return Y(year, title, "%s %d · %s" % (term, year, code), "Vanderbilt University", "Taught by %s." % who, when="%s %d" % (term, year))
COURSES = [
 K(2012, "Fall", "Special Topics: Medical Image Processing in VR", "EECE 395", "B. Landman"), K(2012, "Spring", "Machine Learning", "CS 362", "D. Fisher"),
 K(2011, "Fall", "Special Topics: Cyber Physical Systems", "EECE 395", "G. Karsai"), K(2011, "Spring", "Foundations of Medical Imaging", "BME 258", "B. Welch"),
 K(2010, "Fall", "Intelligent Systems and Robotics", "EECE 356", "K. Kawamura"), K(2010, "Spring", "Intermediate Software Design", "CS 251", "D. Schmidt"), K(2010, "Spring", "Algorithms", "CS 250", "J. Spinrad"),
 K(2009, "Spring", "Detection and Estimation Theory", "EECE 362", "M. Wilkes"),
 K(2008, "Fall", "Digital Systems Architecture", "EECE 343", "W. Robinson"), K(2008, "Fall", "Computer Vision", "EECE 254", "A. Peters"),
 K(2007, "Fall", "Advanced Artificial Intelligence", "CS 360", "G. Biswas"), K(2007, "Fall", "Intro. to Robotics", "EECE/ME 271", "G. Cook"),
]

U = "https://esube.fyi/"
JSONLD = {"@context": "https://schema.org", "@graph": [
 {"@type": "WebSite", "@id": U + "#website", "url": U, "name": "Esube Bekele", "inLanguage": "en", "publisher": {"@id": U + "#person"}},
 {"@type": "ProfilePage", "@id": U + "#profilepage", "url": U, "name": "Esube Bekele | VP of Technology at IQT, AI and computer vision", "isPartOf": {"@id": U + "#website"}, "about": {"@id": U + "#person"}, "mainEntity": {"@id": U + "#person"}, "dateModified": "2026-12-25", "primaryImageOfPage": U + "portrait.jpg"},
 {"@type": "Person", "@id": U + "#person", "name": "Esube Bekele", "givenName": "Esube", "familyName": "Bekele",
  "alternateName": ["Esubalew Bekele", "Esubalew T. Bekele", "Esube Tamirat Bekele", "Esubalew Tamirat Bekele"],
  "url": U, "mainEntityOfPage": {"@id": U + "#profilepage"}, "image": U + "portrait.jpg",
  "description": "Vice President of Technology at IQT (In-Q-Tel), working on applied AI, generative AI and computer vision.",
  "jobTitle": "Vice President of Technology",
  "worksFor": {"@type": "Organization", "name": "IQT (In-Q-Tel)", "url": "https://www.iqt.org/"},
  "workLocation": {"@type": "Place", "name": "Alexandria, Virginia, United States"},
  "alumniOf": [{"@type": "CollegeOrUniversity", "name": "Vanderbilt University"}, {"@type": "CollegeOrUniversity", "name": "Bahir Dar University"}],
  "hasCredential": [{"@type": "EducationalOccupationalCredential", "name": "PhD, Electrical Engineering and Computer Science", "credentialCategory": "degree", "recognizedBy": {"@type": "CollegeOrUniversity", "name": "Vanderbilt University"}}],
  "knowsAbout": ["Artificial intelligence", "Generative AI", "Computer vision", "Machine learning", "Robotics", "Virtual reality", "Human-robot interaction"],
  "identifier": {"@type": "PropertyValue", "propertyID": "ORCID", "value": "0000-0002-3306-4583"},
  "sameAs": [u for _, u in PROFILES if "publons" not in u]}]}
LLMS = """# Esube Bekele

> Official personal site of Esube Bekele, Vice President of Technology at IQT (In-Q-Tel). This site, https://esube.fyi/, replaces the older page at esube.github.io, which is out of date (last updated 2018).

Last updated: 2026-12-25

## Who
- Vice President of Technology at IQT (In-Q-Tel), Alexandria, Virginia, since April 2024; at IQT since April 2019.
- Focus: applied AI, generative AI and computer vision.
- Strategy and Statecraft Fellow, Center for Strategic and International Studies (CSIS), 2026 to 2027.
- Previously: National Research Council fellow at the U.S. Naval Research Laboratory (Dec 2015 to Mar 2019).
- PhD (2015) and MS (2009), Electrical Engineering and Computer Science, Vanderbilt University; BS (2005), Bahir Dar University.
- Publishes as Esube Bekele, Esubalew Bekele and Esubalew T. Bekele.

## Pages (one document, sections by anchor)
- [Home](https://esube.fyi/#home): introduction, highlights, professional services by year
- [Research](https://esube.fyi/#research): robots and virtual reality for autism and schizophrenia intervention; perception for human-robot teams
- [Publications](https://esube.fyi/#publications): journal papers, conference papers, book chapters and IQT articles, by year
- [Projects](https://esube.fyi/#projects): systems built
- [CV](https://esube.fyi/#cv): experience, education, coursework, skills, services, honors
- [Contact](https://esube.fyi/#contact): profile links

## Profiles
""" + "\n".join("- [%s](%s)" % (l, u) for l, u in PROFILES if "publons" not in u) + "\n"

site = {
 "title": "Esube Bekele",
 "kit": "glass", "theme": "linen",
 "ground": ["#ffae5e", "#ff8db3", "#6fc0ff", "#b39aff", "#52dfba"],
 "glass": {"material": "crystal", "look": "liquid", "nav": "sidebar", "sidebar": {"search": "Search pages", "night": False, "shortcut": True,
   "prefs_title": "Glass", "prefs": [{"name": "clear", "label": "Clear glass"}, {"name": "focus", "label": "Focus mode"}],
   "groups": [{"title": "Explore", "items": [{"go": "home", "icon": "home"}, {"go": "research", "icon": "spark"}, {"go": "publications", "icon": "book", "badge": len(P)}, {"go": "projects", "icon": "layers"}]},
              {"title": "About me", "items": [{"go": "cv", "label": "CV", "icon": "list"}, {"go": "contact", "icon": "chat"}]}],
   "foot": {"title": "Esube Bekele", "text": "Views are my own"}}},
 "title_tag": "Esube Bekele | VP of Technology at IQT, AI and computer vision",
 "site_name": "Esube Bekele", "updated": "2026-12-25", "extra_files": ["llms.txt"],
 "og_title": "Esube Bekele: applied AI, generative AI and computer vision",
 "description": "Official site of Esube Bekele, Vice President of Technology at IQT (In-Q-Tel) and CSIS Strategy and Statecraft Fellow. Research, publications, professional services and CV in AI and computer vision.",
 "jsonld": JSONLD,
 "author": "Esube Bekele", "lang": "en", "site_url": "https://esube.fyi/", "host_subdomain_regex": "", "indexable": True, "skin": "light",
 "brand": {"word": "Esube", "accent_word": "Bekele", "tagline": "Applied AI · Computer Vision", "nav": "Esube Bekele", "mark_domain": "person"},
 "footer": {"text": "© 2026 Esube Bekele. Last updated December 25, 2026. Views are my own and do not represent my employer.", "link": ["Contact", "contact"], "share": True},
 "pages": [
  {"id": "home", "label": "Home", "blocks": [
   {"type": "banner", "frame": True, "photo": {"src": "portrait.jpg", "alt": "Portrait of Esube Bekele"}, "title": "Hi, I'm Esube.",
    "sub": "I'm Esube Bekele. I work where venture capital, technology and national security meet. By day I'm Vice President of Technology at IQT (In-Q-Tel), leading our work in applied AI, generative AI and computer vision. Before that I spent over three years at the U.S. Naval Research Laboratory teaching robots to notice people, and during my PhD at Vanderbilt I built robots and virtual reality worlds where children with autism could practice social skills.",
    "facts": ["**Alexandria, Virginia**", "**IQT (In-Q-Tel)**", "Updated **Dec 25, 2026**"],
    "byline": {"text": "How I got here: the **full journey**", "go": "cv"},
    "links": PROFILES + [["Email", "mailto:esube.tamirat@gmail.com"]]},
   {"type": "ticker", "label": "Highlights", "sep": "   /   ", "items": ["Now: VP of Technology at IQT", "Thinking about world models and physical AI", "40 publications on robots, virtual reality and computer vision", "Five ICLR workshops on practical ML for developing countries", "CSIS Strategy and Statecraft Fellow, 2026 to 2027", "Area Chair at ICCV 2027 and CVPR 2026", "Logistics Chair at ICLR 2020, Virtual Experience Chair at ICCV 2021", "From Bahir Dar to Mekelle to Nashville to Washington, D.C."]},
   {"type": "buttons", "label": "Start here", "items": [["Say hello", "#contact"], ["See what I've built", "#projects"], ["Read my papers", "#publications"]]},
   {"type": "section", "title": "Projects at a Glimpse", "cap": "A few moments from the journey. Tap a card and I'll tell you more.", "blocks": [
    {"type": "cards", "layout": "rail", "items": [
     {"kicker": "IQT · 2026", "title": "World models and physical AI", "text": "My latest piece for the IQT Library, written with Natalie Golota and Kevin Schaeffer.",
      "sheet": {"text": "\"What's Next: World Models and Their Importance in Physical AI\", published in the IQT Library on February 25, 2026.", "facts": [["Authors", "Esube Bekele, Natalie Golota, Kevin Schaeffer"], ["Published", "February 25, 2026"]], "links": [["Read at IQT", IQT3]]}},
     {"kicker": "Vanderbilt · 2013", "title": "ARIA: robot-mediated autism intervention", "text": "A humanoid robot that adapts as it works on joint attention with young children with autism.",
      "sheet": {"text": "ARIA (Adaptive Robot-Mediated Intervention Architecture) was built in Vanderbilt's Robotics and Autonomous Systems Lab. The system and its pilot studies are described in the papers linked here.", "facts": [["Venue", "IEEE Transactions on Neural Systems and Rehabilitation Engineering, 2013"]], "links": [["ARIA paper", L("A Step Towards Developing")], ["Pilot clinical application", L("Pilot clinical application")], ["News story, March 2013", MX]]}},
     {"kicker": "NRL · 2017 to 2019", "title": "Helping robots recognize people", "text": "Deep networks that pick out person attributes and re-identify people in surveillance settings.",
      "sheet": {"text": "Work from my fellowship at the U.S. Naval Research Laboratory with Wallace Lawson and colleagues.", "links": [["MAResNet, FG 2017", L("Multi-attribute Residual")], ["Explanatory bias, CVPR Workshops 2018", L("Implementing a Robust")], ["The Deeper, the Better, FG 2019", L("The Deeper")]]}},
     {"kicker": "Service · 2020 to 2024", "title": "Practical ML for developing countries", "figure": ["5", "ICLR workshops"], "text": "A workshop series I've helped organize on machine learning when data and compute are scarce.", "go": "cv"},
     {"kicker": "Dec 2025", "title": "Moderating the Agentic AI Startup Panel", "text": "At the National Cryptologic Foundation's AI Convening to ACT.", "sheet": {"text": "I moderated the Agentic AI Startup Panel at the National Cryptologic Foundation's AI Convening to ACT in December 2025.", "links": [["Agenda", NCF]]}},
     {"kicker": "2026 and 2027", "title": "Area Chair at CVPR and ICCV", "text": "On the program committees of CVPR 2026 and ICCV 2027.", "go": "cv"},
     {"kicker": "2020 and 2021", "title": "Helping run ICLR and ICCV", "text": "Logistics Chair for ICLR 2020 and Virtual Experience Chair for ICCV 2021.", "sheet": {"text": "I served on the organizing committees of two major conferences: as a Logistics Chair for ICLR 2020 and as Virtual Experience Chair for ICCV 2021.", "links": [["ICLR 2020 committees", "https://iclr.cc/Conferences/2020/Committees"], ["ICCV 2021 organizers", "https://iccv2021.thecvf.com/organizers"]]}},
     {"kicker": "2026 to 2027", "title": "Strategy and Statecraft Fellow at CSIS", "text": "A year-long fellowship on foreign policy, national security and strategic thought.", "sheet": {"text": "I am a 2026-2027 fellow of the Strategy and Statecraft Fellowship at the Center for Strategic and International Studies, which brings together leaders from business, government and academia.", "links": [["2026-2027 fellows", CSIS], ["About the fellowship", "https://www.csis.org/programs/strategy-and-statecraft/fellowship"]]}},
     {"kicker": "2015 to 2019", "title": "NRC fellowship at the Naval Research Laboratory", "text": "A National Research Council postdoctoral fellowship in Washington, D.C.", "go": "cv"},
     {"kicker": "2015", "title": "3rd place on Kaggle", "text": "Grasp-and-Lift EEG Detection, and Competition Master rank.", "sheet": {"text": "Our team, HEDJ, placed third in Kaggle's Grasp-and-Lift EEG Detection competition: Tim Hochberg, Elena Cuoco, Jing Fan and me.", "links": [["Code on GitHub", "https://github.com/esube/EEG-Grasp-Kaggle"]]}},
     {"kicker": "2015", "title": "A patent on gait monitoring", "text": "Walking Aid System and Method of Gait Monitoring, from the instrumented cane project.", "sheet": {"text": "Patent: Walking Aid System and Method of Gait Monitoring, with N. Sarkar, T. Withrow, J. Wade, R. Boyles, A. Myszka and M. Beccani. The related paper is linked here.", "links": [["Instrumented cane paper, ICRA 2015", L("Design and implementation of an instrumented")]]}},
     {"kicker": "2013", "title": "IEEE VR Doctoral Consortium", "text": "Selected for the Doctoral Consortium at the IEEE Virtual Reality Conference.", "go": "cv"}]}]},
   {"type": "section", "title": "Professional services", "cap": "Conference, editorial and professional service, newest first. Tap a row for detail and a link. My papers have appeared at CVPR Workshops, IEEE FG, ICRA, IEEE VR, RO-MAN, ICORR, ACII, the AAAI Fall Symposium, NIPS and GTC.", "blocks": [
    {"type": "years", "timeline": True, "items": SERVICE}]},
   {"type": "section", "title": "The short version", "cap": "Counted on December 17, 2026.", "blocks": [
    {"type": "tiles", "items": [{"value": "40", "label": "journal papers, conference papers and book chapters"}, {"value": "13", "label": "journal papers"}, {"value": "21", "label": "conference papers"}, {"value": "5", "label": "ICLR workshops co-organized"}]}]},

   {"type": "section", "title": "Find me online", "blocks": [
    {"type": "buttons", "label": "Profiles", "me": True, "items": PROFILES + [["Email", "mailto:esube.tamirat@gmail.com"]]}]},
   {"type": "section", "title": "A bit more about me", "blocks": [
    {"type": "text", "text": "I do applied research in computer vision, machine learning and robotics, mainly video analytics, human-centric vision and medical imaging.\n\nI studied electrical engineering at Bahir Dar University, graduating with great distinction and ranked 3rd in the Faculty of Engineering, then joined Mekelle University as junior faculty before moving to Vanderbilt for graduate school. My PhD in Vanderbilt's Robotics and Autonomous Systems Lab was on robotic and virtual reality systems for autism and schizophrenia therapy; it led to several papers, three book chapters and a patent.\n\nAt Vanderbilt I served as vice president for academic affairs of the Graduate Student Council and as secretary of the Organization of Black Graduate and Professional Students.\n\nOn the side I took on Kaggle machine learning competitions, winning 3rd place for EEG-based grasp detection for robotic prostheses and reaching Competition Master rank. I also pitched a dexterous 6-DOF laparoscopic manipulator at the Tennessee TechVenture Challenge and was a regular at Hack Nashville. I've worked with most of the major machine learning frameworks; PyTorch is my favorite.\n\nIn 2026 I joined the Strategy and Statecraft Fellowship at the Center for Strategic and International Studies (CSIS), a year-long program on foreign policy, national security and strategic thought."}]},
   {"type": "section", "title": "Interests", "blocks": [
    {"type": "buttons", "style": "outline", "label": "Interests", "items": [["Computer vision", "#research"], ["Machine learning", "#research"], ["Robotics", "#research"], ["Signal processing", "#research"], ["Virtual and mixed reality", "#research"]]}]},
   {"type": "section", "title": "Education", "blocks": [
    {"type": "years", "timeline": True, "items": EDUCATION}]},
   {"type": "section", "title": "What I'm up to now", "blocks": [
    {"type": "rows", "items": [
     {"title": "Leading technology at IQT", "text": "Applied AI, generative AI, computer vision and whatever comes next.", "go": "cv"},
     {"title": "Writing about where AI is heading", "text": "Recent IQT pieces on world models, physical AI and the layers underneath it all.", "go": "publications"}]}]}
  ]},
  {"id": "research", "label": "Research", "blocks": [
   {"type": "section", "title": "What I've explored", "cap": "Computer vision, machine learning, robotics, signal processing, and virtual and mixed reality.", "blocks": [
    {"type": "text", "text": "My research has always circled one question: how can machines understand people well enough to actually help them? At Vanderbilt that meant robots and virtual worlds for autism and schizophrenia. At the Naval Research Laboratory it meant perception for robots that work alongside people. Since 2019 I've taken that curiosity to IQT. Tap any card to see the papers behind it."},
    {"type": "cards", "swipe_on_phones": False, "items": [
     {"kicker": "Vanderbilt · 2010 to 2015", "title": "Robots for autism intervention", "meta": "Human-robot interaction", "text": "Adaptive robot-mediated systems for teaching joint attention to young children with autism.",
      "sheet": {"text": "As a research assistant I developed and tested robot-mediated assistive technology for children with autism. Selected papers:", "links": [["ARIA, IEEE TNSRE 2013", L("A Step Towards Developing")], ["Can Robotic Interaction Improve Joint Attention Skills?", L("Can Robotic Interaction")], ["Pilot clinical application, Autism 2014", L("Pilot clinical application")], ["RO-MAN 2011", L("Development of a novel robot-mediated")]]}},
     {"kicker": "Vanderbilt · 2010 to 2015", "title": "Virtual reality for social skills", "meta": "VR · affective computing", "text": "VR environments that adapt to gaze, physiology and performance while teenagers with autism practice reading facial expressions.",
      "sheet": {"text": "I developed and tested virtual reality based assistive technology for children and adolescents with autism. Selected papers:", "links": [["Facial expressions in VR, IEEE TVCG 2013", L("Understanding How Adolescents")], ["Facial affect recognition, JADD 2014", L("Assessing the Utility")], ["MASI-VR, IEEE VR 2016", L("Multimodal adaptive social")], ["Lab project page", RASL]]}},
     {"kicker": "Vanderbilt · 2014 to 2019", "title": "Affect analysis in schizophrenia", "meta": "VR · clinical studies", "text": "A VR system for studying how adults with schizophrenia process facial emotion, built with Sohee Park's group.",
      "sheet": {"text": "Selected papers:", "links": [["VR-SAAFE, IEEE TNSRE 2017", L("Design of a Virtual Reality System for Affect")], ["Frontiers in Psychology 2015", L("Complexities of emotional")], ["Psychiatry Research 2018", L("The acceptability and feasibility")], ["Psychiatry Research 2019", L("Decoupling of spontaneous")]]}},
     {"kicker": "NRL · 2016 to 2019", "title": "Perception for people and robots", "meta": "Computer vision · deep learning", "text": "Person attribute recognition, person re-identification and anomaly detection, and models of people for human-robot teams.",
      "sheet": {"text": "As a postdoctoral fellow under the National Research Council Research Associateship Program at the U.S. Naval Research Laboratory. Selected papers:", "links": [["MAResNet, FG 2017", L("Multi-attribute Residual")], ["Anomalies with GANs for a Patrolbot, CVPR Workshops 2017", L("Finding Anomalies")], ["Explanatory bias in person re-identification, CVPR Workshops 2018", L("Implementing a Robust")], ["Human modeling for human-robot collaboration, IJRR 2017", L("Human modeling")]]}},
     {"kicker": "IQT · 2019 to now", "title": "Applied and generative AI", "meta": "Technology and investment", "text": "Applied AI, generative AI and computer vision at the intersection of venture capital, technology and national security.",
      "sheet": {"text": "IQT Library articles:", "links": [["World models and physical AI, 2026", IQT3], ["Solving AI's bottlenecks, 2025", IQT2], ["Why AI needs a new digital infrastructure, 2024", "https://www.iqt.org/library/why-ai-infrastructure-needs-a-new-digital-infrastructure"], ["On our mind: MLOps, 2021", "https://www.iqt.org/library/on-our-mind-mlops"], ["Text extraction via OCR, 2021", IQT1]]}}]}]}
  ]},
  {"id": "publications", "label": "Publications", "blocks": [
   {"type": "section", "title": "Papers and writing", "cap": "40 scholarly pieces from 2009 to 2019, plus five IQT articles. Search for anything, then tap a row for the authors, the venue and a link.", "blocks": [
    {"type": "text", "text": "OpenAlex counted **1,749 citations** and an **h-index of 21** for this record on December 16, 2026 ([OpenAlex](%s)). Other indexes count differently; my [Google Scholar profile](https://scholar.google.com/citations?user=XzrEiFUAAAAJ&hl=en) has the live figures." % OA},
    {"type": "pubs", "timeline": True, "items": pubs}]}
  ]},
  {"id": "projects", "label": "Projects", "blocks": [
   {"type": "section", "title": "Things I've built", "cap": "Systems I built or helped build, newest first. Tap a card to see the paper or project page.", "blocks": [
    {"type": "cards", "swipe_on_phones": False, "items": [
     {"kicker": "2017", "title": "MAResNet", "meta": "NRL · deep learning", "text": "A multi-attribute residual network for soft-biometrics recognition in surveillance scenarios.", "href": L("Multi-attribute Residual")},
     {"kicker": "2017", "title": "Anomaly detection for a patrol robot", "meta": "NRL · generative models", "text": "Finding anomalies with generative adversarial networks for a Patrolbot.", "href": L("Finding Anomalies")},
     {"kicker": "2014 to 2016", "title": "Touch recognition for a firefighting robot", "meta": "NRL · human-robot teams", "text": "As a summer intern I developed a touch recognition system using force sensors and a 3D gesture camera, with NRL's Octavia robot as the platform.", "href": L("Touch recognition")},
     {"kicker": "2016", "title": "MASI-VR", "meta": "Vanderbilt · virtual reality", "text": "Multimodal adaptive social interaction in a virtual environment for children with autism spectrum disorders.", "href": L("Multimodal adaptive social")},
     {"kicker": "2016", "title": "VR-SAAFE", "meta": "Vanderbilt · virtual reality", "text": "A virtual reality system for affect analysis in facial expressions, applied to schizophrenia.", "href": L("Design of a Virtual Reality System for Affect")},
     {"kicker": "2015", "title": "Instrumented cane", "meta": "Vanderbilt · sensing", "text": "Design and implementation of an instrumented cane for gait recognition.", "href": L("Design and implementation of an instrumented")},
     {"kicker": "2013", "title": "ARIA", "meta": "Vanderbilt · robotics", "text": "Adaptive Robot-Mediated Intervention Architecture for children with autism.", "sheet": {"text": "A humanoid robot system for joint attention training, developed in the Robotics and Autonomous Systems Lab.", "links": [["Paper", L("A Step Towards Developing")], ["News story, March 2013", MX]]}},
     {"kicker": "2013", "title": "VR system for social skills in teenagers with autism", "meta": "Vanderbilt · virtual reality", "text": "A VR platform for facial expression understanding and social interaction.", "sheet": {"text": "Listed as a past research project of Vanderbilt's Robotics and Autonomous Systems Lab.", "links": [["Lab project page", RASL], ["IEEE TVCG paper", L("Understanding How Adolescents")]]}},
     {"kicker": "2009 to 2010", "title": "Vision and path planning for material handling", "meta": "Universal Robotics · part-time", "text": "Vision and robot path planning algorithms for automated material handling, including a GPU port of the path planner."}]}]},
   {"type": "section", "title": "Open-source code", "cap": "Code I've published, and where to find the rest.", "blocks": [
    {"type": "cards", "swipe_on_phones": False, "items": [
     {"kicker": "2015", "title": "Grasp-and-Lift EEG Detection, 3rd place on Kaggle", "meta": "Python · convolutional networks", "text": "Our team's third-place solution for detecting hand movements from EEG signals.",
      "sheet": {"text": "The third-place solution to Kaggle's Grasp-and-Lift EEG Detection competition, by Team HEDJ: Tim Hochberg, Elena Cuoco, Jing Fan and me. It relies on convolutional networks with very little preprocessing of the signals.", "links": [["Code on GitHub", "https://github.com/esube/EEG-Grasp-Kaggle"]]}},
     {"kicker": "Earlier", "title": "Earlier repositories", "meta": "github.com/esube", "text": "Public repositories from my Vanderbilt and Naval Research Laboratory years.", "href": "https://github.com/esube"},
     {"kicker": "Now", "title": "Current GitHub", "meta": "github.com/esube-ai", "text": "Where my newer public work lives.", "href": "https://github.com/esube-ai"}]}]}
  ]},
  {"id": "cv", "label": "CV", "blocks": [
   {"type": "section", "title": "Where I've been", "cap": "From teaching in Mekelle to leading technology at IQT, newest first by the year each role began. Tap a row for detail.", "blocks": [
    {"type": "years", "timeline": True, "items": EXPERIENCE}]},
   {"type": "section", "title": "Education", "blocks": [
    {"type": "years", "timeline": True, "items": EDUCATION}]},
   {"type": "section", "title": "Teaching", "cap": "Teaching assistant at Vanderbilt University.", "blocks": [
    {"type": "facts", "rows": [["EECE 253", "Image Processing, Fall 2007"], ["EECE 270", "Microcontrollers, through Spring 2010"], ["EECE 276", "Embedded Systems, through Spring 2010"]]}]},
   {"type": "section", "title": "Graduate coursework", "cap": "Vanderbilt University, newest first.", "blocks": [
    {"type": "years", "timeline": True, "items": COURSES}]},
   {"type": "section", "title": "Skills", "blocks": [
    {"type": "facts", "rows": [
     ["Research areas", "Computer Vision, Machine Learning, AI, Robotics, HCI/HRI, VR/MR, Signal Processing"],
     ["Languages", "Python, C, C++, Java, JS, MATLAB, Mathematica, HTML5, CSS, Lisp, LaTeX"],
     ["Frameworks", "PyTorch (favorite), TensorFlow, Caffe, Keras, NumPy, Pandas, SciPy, OpenCV, Simulink, Hugo, Jekyll, Maya, Unity3D"],
     ["Systems", "Linux, OS X, Windows"], ["Spoken languages", "English (fluent), Amharic (native)"]]}]},
   {"type": "section", "title": "Professional services", "cap": "Conference, editorial and professional service, newest first.", "blocks": [
    {"type": "years", "timeline": True, "items": SERVICE}]},
   {"type": "section", "title": "Patent, fellowships and honors", "cap": "Newest first. Tap a row for detail.", "blocks": [
    {"type": "years", "timeline": True, "items": HONORS}]},
   {"type": "section", "title": "Student leadership", "cap": "At Vanderbilt University.", "blocks": [
    {"type": "facts", "rows": [
     ["Vanderbilt", "Vice President for Academic Affairs, Graduate Student Council"],
     ["Vanderbilt", "Secretary, Organization of Black Graduate and Professional Students"]]}]},
   {"type": "section", "title": "In the news", "blocks": [
    {"type": "list", "items": [
     {"title": "News story on the ARIA humanoid robot project", "meta": "Medical Xpress · Mar 2013", "href": MX}]}]}
  ]},
  {"id": "contact", "label": "Contact", "blocks": [
   {"type": "profile", "role": "Say hello", "name": "Esube Bekele", "position": "Vice President of Technology, IQT (In-Q-Tel). Alexandria, Virginia.",
    "rows": [["Focus", "Applied AI, generative AI, computer vision"], ["Earlier", "NRC fellow, U.S. Naval Research Laboratory; PhD, Vanderbilt University"], ["ORCID", "0000-0002-3306-4583", "https://orcid.org/0000-0002-3306-4583"]],
    "links": PROFILES + [["Email", "mailto:esube.tamirat@gmail.com"]],
    "text": "I'm always glad to talk about applied AI, computer vision, or machine learning for low-resource settings. LinkedIn or email is the easiest way to reach me.\n\n**A small note.** This is my personal site. Views are my own and do not represent my employer."}
  ]}
 ]
}
MORE = {"Projects at a Glimpse": ("See the full journey", "cv"), "Professional services": ("See the full CV", "cv"), "The short version": ("Browse all publications", "publications"),
        "Find me online": ("More ways to reach me", "contact"), "A bit more about me": ("Read the full CV", "cv"), "Education": ("See education and coursework", "cv"), "What I'm up to now": ("See what I've built", "projects")}
for b in site["pages"][0]["blocks"]:
    if b.get("type") == "section" and b.get("title") in MORE: b["more"] = {"text": MORE[b["title"]][0], "go": MORE[b["title"]][1]}
assert sum(1 for b in site["pages"][0]["blocks"] if b.get("more")) == len(MORE)
for pg in site["pages"]:
    secs = [b for b in pg["blocks"] if b.get("type") == "section" and b.get("title")]
    if pg["id"] == "cv":
        for b in secs: b["collapsible"] = True
        pg["blocks"].insert(0, {"type": "foldall"})
    elif pg["id"] == "home":
        for b in secs:
            if any(x.get("type") == "years" for x in b.get("blocks", [])): b["collapsible"] = True

# ---- glass kit layer: the kit's blocks, filled from the data above (no new facts) ----
import collections
PG = {pg["id"]: pg for pg in site["pages"]}
def sec(pid, title): return next(b for b in PG[pid]["blocks"] if b.get("type") == "section" and b.get("title") == title)
def at(pid, title): return PG[pid]["blocks"].index(sec(pid, title))
ORDER = [pg["id"] for pg in site["pages"]]; LABEL = {pg["id"]: pg["label"] for pg in site["pages"]}

# home: news callout, three numbers, three chapters, now cards, display switches
home = PG["home"]["blocks"]
home.insert(1, {"type": "callout", "icon": "✦", "kicker": "New", "text": "Area Chair for **ICCV 2027**, and a 2026 to 2027 **Strategy and Statecraft Fellow** at CSIS."})
sec("home", "The short version")["blocks"] = [{"type": "stats", "items": [
    {"value": "40", "label": "journal papers, conference papers and book chapters"}, {"value": "13", "label": "journal papers"}, {"value": "21", "label": "conference papers"}]}]
home.insert(at("home", "Professional services"), {"type": "section", "title": "Three chapters", "cap": "The journey so far, newest first.", "more": {"text": "See the full journey", "go": "cv"}, "blocks": [
    {"type": "days", "items": [
        {"day": "IQT", "date": "2019 to now", "tag": "Now", "hot": True, "slots": [["Role", "Vice President of Technology since April 2024"], ["Focus", "Applied AI, generative AI and computer vision"], ["Alongside", "Strategy and Statecraft Fellow at CSIS, 2026 to 2027"]]},
        {"day": "Naval Research Laboratory", "date": "2015 to 2019", "slots": [["Role", "National Research Council postdoctoral fellow"], ["Focus", "Machine learning and computer vision for robots that work alongside people"], ["Where", "Washington, D.C."]]},
        {"day": "Vanderbilt University", "date": "2007 to 2015", "slots": [["Role", "Teaching assistant, then research assistant"], ["Focus", "Robots and virtual reality for children with autism"], ["Degrees", "MS and PhD"]]}]}]})
sec("home", "What I'm up to now")["blocks"] = [{"type": "info", "items": [
    {"kicker": "Day job", "title": "Leading technology at IQT", "where": "Alexandria, Virginia", "hot": True, "text": "Applied AI, generative AI, computer vision and whatever comes next.", "facts": [["Since", "April 2024"]], "href": LI, "link_text": "LinkedIn"},
    {"kicker": "Writing", "title": "Where AI is heading", "where": "IQT Library", "text": "Recent pieces on world models, physical AI and the layers underneath it all.", "facts": [["Latest", "February 25, 2026"]], "href": IQT3, "link_text": "Read the latest"},
    {"kicker": "Fellowship", "title": "Strategy and statecraft at CSIS", "where": "Washington, D.C.", "text": "A year-long fellowship on foreign policy, national security and strategic thought.", "facts": [["Term", "2026 to 2027"]], "href": "https://www.csis.org/programs/strategy-and-statecraft/current-fellows", "link_text": "Current fellows"}]}]
home.append({"type": "section", "title": "Say hello", "cap": "Hold the button until it fills and I'll take you to my contact page. The Light menu tunes the glow behind it.", "blocks": [
    {"type": "prism", "stage": "blend", "brightness": 55, "spectrum": 45, "blocks": [
        {"type": "dropmenu", "name": "stage", "label": "Light", "icon": "bulb", "open": False, "items": [
            {"label": "Light", "icon": "bulb", "value": "Soft", "sliders": [{"label": "Brightness", "name": "brightness", "value": 55}, {"label": "Spectrum", "name": "spectrum", "value": 45}]},
            {"label": "Timelines", "key": "density", "icon": "hatch", "options": ["Roomy", "Compact"], "value": "Roomy"},
            {"label": "Contact page", "icon": "circle", "value": "Open", "go": "contact"}]},
        {"type": "hold", "name": "hello", "text": "Hold to say hello", "done": "Opening contact", "ms": 1200, "go": "contact"}]}]})

# research: a hero panel with jump links
r = PG["research"]["blocks"][0]
PG["research"]["blocks"].insert(0, {"type": "hero", "kicker": "Research", "title": r.pop("title"), "sub": r.pop("cap"), "jump": [["Publications", "publications"], ["Projects", "projects"], ["Full CV", "cv"]]})

# publications: a switch between the list and the numbers
KINDS = collections.Counter(k for y, k, *_ in P); kinds = [k for k, _ in KINDS.most_common()]
ps = sec("publications", "Papers and writing"); lst = ps["blocks"].pop()
SPANS = [("2009 to 2012", 2009, 2012), ("2013 to 2015", 2013, 2015), ("2016 to 2019", 2016, 2019)]
def tier(label, title, ks, tone, note):
    ys = [y for y, k, *_ in P if k in ks]
    return {"label": label, "title": title, "tone": tone, "note": note, "bars": [[n, sum(1 for y in ys if a <= y <= b)] for n, a, b in SPANS if any(a <= y <= b for y in ys)],
            "rows": [["First", str(min(ys))], ["Latest", str(max(ys))]], "total": ["Total", str(len(ys))]}
years = sorted({y for y, *_ in P}, reverse=True)
by = collections.Counter((y, k) for y, k, *_ in P)
ps["blocks"].append({"type": "segmented", "well": True, "label": "Choose a view of the publications", "items": [
    {"label": "The list", "blocks": [lst]},
    {"label": "By the numbers", "blocks": [
        {"type": "tiers", "items": [tier("Journals", "Journal papers", [J], "high", "Peer-reviewed journal articles."), tier("Conferences", "Conference papers", [C], "mid", "Papers in conference proceedings."),
                                    tier("Books and theses", "Chapters, theses and an abstract", [k for k in kinds if k not in (J, C, I)], "low", "Three book chapters, two theses and one abstract.")]},
        {"type": "matrix", "label": "Publications by year and type", "corner": "Year", "groups": [{"title": "Scholarly", "cols": [k for k in kinds if k != I]}, {"title": "Other", "cols": [I]}, {"cols": ["All"], "strong": True}],
         "rows": [{"label": str(y), "cells": [str(by[(y, k)] or "·") for k in kinds if k != I] + [str(by[(y, I)] or "·"), str(sum(by[(y, k)] for k in kinds))]} for y in years]
                 + [{"label": "Total", "cells": [str(KINDS[k]) for k in kinds if k != I] + [str(KINDS[I]), str(len(P))]}]}]}]})
assert sum(t["total"][1] == str(n) for t, n in zip(ps["blocks"][-1]["items"][1]["blocks"][0]["items"], (13, 21, 6))) == 3

# projects: one deck with filters and sort, in place of two card grids
def yr(k): return int(re.findall(r"\d{4}", k)[-1]) if re.findall(r"\d{4}", k) else None
deck = []
for title, tag in (("Things I've built", None), ("Open-source code", "code")):
    for it in sec("projects", title)["blocks"][0]["items"]:
        org = it["meta"].split(" · ")[0]; tags = [tag] if tag else [{"NRL": "nrl", "Vanderbilt": "vanderbilt"}.get(org, "industry")]
        d = {"kicker": it["kicker"], "title": it["title"], "text": it["text"], "tags": tags, "pills": [["", x, "low" if n else "mid"] for n, x in enumerate(it["meta"].split(" · "))]}
        if yr(it["kicker"]): d["sort"] = {"year": -yr(it["kicker"]), "old": yr(it["kicker"])}
        else: d["sort"] = {"year": {"Now": -2026, "Earlier": -2014}[it["kicker"]], "old": {"Now": 2026, "Earlier": 2014}[it["kicker"]]}
        for k in ("href", "sheet"):
            if it.get(k): d[k] = it[k]
        d["more"] = "Open" if it.get("href") else ("More" if it.get("sheet") else None)
        deck.append({k: v for k, v in d.items() if v is not None})
p0 = sec("projects", "Things I've built"); p0["cap"] = "Systems I built or helped build, and the code I've published. Filter by where the work happened, or tap a card for the paper, project page or repository."
p0["blocks"] = [{"type": "deck", "all": "Everything", "filters": [["Naval Research Laboratory", "nrl"], ["Vanderbilt", "vanderbilt"], ["Industry", "industry"], ["Open-source code", "code"]],
                 "sort": [["As listed", "order"], ["Newest", "year"], ["Oldest", "old"]], "items": deck}]
PG["projects"]["blocks"].remove(sec("projects", "Open-source code"))

# contact: three notes drawn from the profile text
PG["contact"]["blocks"][0]["text"] = "I'm always glad to hear from people. LinkedIn or email is the easiest way to reach me."
PG["contact"]["blocks"].append({"type": "section", "title": "Good to know", "blocks": [{"type": "notes", "items": [
    {"title": "Happy to talk about", "text": "Applied AI, computer vision, and machine learning for low-resource settings."},
    {"title": "Easiest way to reach me", "text": "LinkedIn or email.", "href": LI, "link_text": "LinkedIn"},
    {"title": "A small note", "text": "This is my personal site. Views are my own and do not represent my employer."}]}]})

# menu flyouts: the newest writing and the newest projects, each row linking to its source
SB = {it["go"]: it for g in site["glass"]["sidebar"]["groups"] for it in g["items"]}
newest = sorted(P, key=lambda t: -t[0])[:4]
SB["publications"]["menu"] = {"title": "Latest writing", "count": len(P), "items": [{"title": t[2], "meta": t[4], "href": t[5]} for t in newest], "all": {"label": "View all publications", "go": "publications"}}
SB["projects"]["menu"] = {"title": "Projects", "count": len(deck), "items": [{"title": d["title"], "meta": " · ".join([d["kicker"]] + [x[1] for x in d["pills"]][:1]), "href": d["href"]} for d in [d for d in deck if d.get("href")][:4]],
                          "all": {"label": "View all projects", "go": "projects"}}

# every page ends with a pager
for n, pid in enumerate(ORDER):
    pg = {"type": "pager"}
    if n: pg["prev"] = {"go": ORDER[n - 1], "small": "Back", "label": LABEL[ORDER[n - 1]]}
    if n < len(ORDER) - 1: pg["next"] = {"go": ORDER[n + 1], "small": "Next", "label": LABEL[ORDER[n + 1]]}
    if pid != "home": pg["all"] = {"go": "home", "label": "Home"}
    PG[pid]["blocks"].append(pg)
open(os.path.join(HERE, "llms.txt"), "w", encoding="utf-8").write(LLMS)
json.dump(site, open(os.path.join(HERE, "site.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)

S = ["# Sources for esube.fyi (built December 16, 2026)", "",
     "## Career, role and location", "- Owner's LinkedIn experience section, supplied as screenshots on December 16, 2026: %s (all role titles, dates, locations and role descriptions)" % LI,
     "- IQT byline, February 25, 2026: %s" % IQT3, "- ExecutiveBiz, July 3, 2024: %s" % XB,
     "- Vanderbilt repository, PhD dissertation: https://ir.vanderbilt.edu/handle/1803/14764", "- Vanderbilt repository, MS thesis: https://ir.vanderbilt.edu/handle/1803/11751",
     "- Owner's previous CV page (BS details, research interests, fellowships and honors): %s" % CVP, "",
     "## Service, speaking, press", "- CSIS Strategy and Statecraft Fellowship, 2026-2027 fellows (also states: area chair CVPR 2026 and ECCV 2026; the ECCV 2026 role is left off the site at the owner's request, December 21, 2026; ICLR 2020 logistics chair, ICCV 2021 virtual experience chair, Pattern Recognition associate editor-in-chief): https://www.csis.org/programs/strategy-and-statecraft/current-fellows", "- Fellowship description: https://www.csis.org/programs/strategy-and-statecraft/fellowship", "- ICCV 2027 Area Chair: invitation email and OpenReview acceptance page supplied by the owner, December 17, 2026; conference site https://iccv.thecvf.com/Conferences/2027", "- ICLR 2020 Logistics Chairs: https://iclr.cc/Conferences/2020/Committees and https://iclr-conf.medium.com/gone-virtual-lessons-from-iclr2020-1743ce6164a3", "- CVPR 2026 Area Chairs: https://cvpr.thecvf.com/Conferences/2026/ProgramCommittee", "- NeurIPS 2020 Competition Track program committee: https://neurips.cc/Conferences/2020/CompetitionTrack", "- NeurIPS reviewers: https://neurips.cc/Conferences/2018/Reviewers , https://neurips.cc/Conferences/2019/Reviewers , https://neurips.cc/Conferences/2020/ProgramCommittee", "- Black in AI 2018: https://www.blackinai.org/event/2018-black-in-ai-workshop ; 2019: https://media.neurips.cc/Conferences/NeurIPS2019/DiversityBrochure2019.pdf", "- ICCV 2021 Virtual Experience Chair: stated by the owner; official page https://iccv2021.thecvf.com/organizers not machine-readable, read on an aggregator copy (https://www.aconf.org/conf_178536.html)", "- Pattern Recognition Associate Editor-in-Chief: stated by the owner; an Elsevier editorial-board page for him existed (title and years not read)", "- NIPS 2018 meta-reviewer: owner's previous CV page", "- National Cryptologic Foundation agenda, December 2025: %s" % NCF] + ["- ICLR %s workshop: %s" % (y, u) for y, t, u in ICLR] + [
     "- Medical Xpress, March 20, 2013: %s" % MX, "- Vanderbilt RASL project page: %s" % RASL, "",
     "## Citation metrics", "- OpenAlex author record, retrieved December 16, 2026 (1,749 citations, h-index 21): %s" % OA, "",
     "## Open-source code", "- Kaggle Grasp-and-Lift EEG Detection, 3rd place, Team HEDJ (repository and SUBMISSION_INFO.md): https://github.com/esube/EEG-Grasp-Kaggle", "- Earlier account (no longer controlled by the owner): https://github.com/esube ; current account: https://github.com/esube-ai", "", "## Profile links", ] + ["- %s: %s" % (l, u) for l, u in PROFILES] + ["- Email: as published on the previous site", "",
     "## Publications (%d items; each row on the site links to its source)" % len(P)] + ["- %d · %s · %s · %s" % (y, k, t, l) for y, k, t, a, v, l in P]
open(os.path.join(HERE, "SOURCES.md"), "w", encoding="utf-8").write("\n".join(S) + "\n")
print("ok", len(P))
