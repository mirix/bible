We are going to revise our translation to align it better with the Grabar texts.

Consider this as a new project to be initiated from scratch.

• Do not overwrite CLAUDE.md. Back it up and create a fresh one.

• Do not overwrite the current translation. Create a new folder for the new translation.

• We will use the old translation of the basis for the new.

• All the notes and comments you have already written down should speed up the work considerably as, for the most, should save us from having to check the scanned documents and the sources again.

• For the revision, we will use the same approach, book by book and chapter by chapter. Clearing the session in between subtantial chunks to prevent compressions artifacts and context fatigue.

• For this revision we will omit the notes and the critial aparatus. We will keep only the original text.

• Once the new revised translation is complete, we will clear the memory again and check if thoroughly for completness.

• Finally, we will clear the memory again and check it thoroughly for consistency. Make sure the style and translation choices are coherent and homogeneus.

• Prior to committing to any work, and in order too prevent omissions and mistakes, create a detailed work plan and checklist beforehand. Follow the checklist strictly.


SOME CONSIDERATIONS TO BE DISCUSSED

Here is a formal technical report detailing the methodological findings and the exact textual adjustments needed to audit and revise your existing translations a posteriori.

Textual Audit & Revision Report: Aligning the Zohrab Translation with the 5th-Century Armenian (Grabar) Tradition


1. Executive Summary

A review of the current translation methodology reveals a structural conflict between two distinct philological goals: reconstructing a pre-Constantinian Greek/Syriac text versus translating the historical 5th-century Classical Armenian (Grabar) Bible.
Under the current rules (specifically Section 4B.2), whenever the 1805 Zohrab text aligns with the Byzantine textual tradition against the Alexandrian Greek text (SBLGNT), the translator is instructed to overwrite the Armenian wording with SBLGNT. Because the 5th-century Armenian Vulgate (Arm2, finalized shortly after 431 CE) was explicitly revised against early Constantinopolitan/Byzantine Greek manuscripts, replacing Byzantine-aligned Armenian readings with SBLGNT does not recover an older Armenian text—it replaces the 5th-century Armenian Bible with a 2nd–3rd century Egyptian Greek text that the Armenian Church never used.
To ensure that the completed chapters remain loyal to the 5th-century Armenian manuscripts, a post-hoc audit and revision should be applied to existing output files.

2. Core Methodological Corrections


A. Re-evaluating Arm2 and the Byzantine Text

• Historical Context: After the Council of Ephesus (431 CE), disciples of Sahak Partev and Mesrop Mashtots brought authoritative Greek manuscripts from Constantinople to revise the initial Syriac-based Armenian translation (Arm1). Those Constantinopolitan manuscripts already represented an early Byzantine text-type.
• Impact on Existing Translations: Where existing chapters bracketed or replaced Zohrab's wording simply because Zohrab == Byzantine and Zohrab != SBLGNT, the resulting English text ceases to be a translation of the 5th-century Armenian Bible.
• Corrective Action: Restore Zohrab’s Grabar wording as the primary English text in all cases where Zohrab reflects the standard 5th-century Arm2 revision. Relegate SBLGNT Alexandrian divergences to the end-of-chapter textual apparatus as comparative notes rather than textual overrides.

B. Distinguishing Medieval Scribal Drift from 5th-Century Arm2

• Historical Context: Zohrab's 1805 main text reproduces a single primary manuscript—Venice Mekhitarist MS 1508, copied in 1319 CE in Cilicia. While MS 1508 largely preserves the 5th-century Arm2 text, it also contains occasional 12th–14th century Cilician grammatical smoothings, medieval Byzantine expansions, and Latin Vulgate harmonizations.
• Corrective Action: Use SBLGNT and the Syriac Peshitta not to overwrite authentic Arm2 readings, but as diagnostic filters to detect post-5th-century medieval additions in MS 1508—specifically when Zohrab's own footnotes preserve the shorter or unharmonized reading.

C. Critical Evaluation of Zohrab’s Footnotes (Arm-codd)

• Historical Context: Zohrab’s bottom apparatus collates roughly 8 to 20 manuscripts alongside Oskan Yerevantsi’s 1666 printed edition. These footnotes are not uniformly 5th-century witnesses; they mix ancient uncial (erkat'agir) manuscripts (such as the 9th-century Queen Mlk'e Gospels and 10th-century Etchmiadzin Gospels) with late medieval copies and Oskan’s Latinized edits.
• Corrective Action:
	• Promote a footnote to the main text only when external early witnesses (SBLGNT, Rahlfs LXX, Cambridge LXX, or the Peshitta) confirm that the footnote preserves an older Arm1 or early Arm2 reading against a medieval or Latinized corruption in MS 1508.
	• Reject a footnote (keeping it solely in the apparatus) when it reflects an isolated medieval scribal error (ոմանք / "some copies") or a 17th-century Vulgate harmonization from Oskan (Ոսկան).

D. Demoting Greek and Syriac from Editorial Overrides to Lexical Controls

• Old Testament & New Testament Alignment: Neither Rahlfs LXX, SBLGNT, nor the Peshitta should be used to alter the semantic wording of the Armenian main text when the Armenian manuscripts are unanimous.
• Proper Role: Greek and Syriac witnesses serve strictly as a lexical compass—helping clarify ambiguous Grabar syntax, confirm whether an unusual phrase is a Semitic idiom from the Arm1 layer, or verify whether an Old Testament addition is a 5th-century Hexaplaric insertion marked with Origen’s asterisk (※).

3. A Posteriori Revision Protocol for Completed Chapters

When auditing previously generated chapters in output_translation/, apply the following four-step review to every verse flagged in the chapter's apparatus:
1. Audit SBLGNT Replacements (NT): Check every verse where the current English text followed SBLGNT against Zohrab.
	• If Zohrab’s text represents the standard Arm2 (Constantinopolitan) reading and has no earlier Armenian manuscript support in Zohrab's footnotes for the SBLGNT reading, restore the literal translation of Zohrab’s Grabar to the main text and move the SBLGNT reading to the apparatus.
2. Verify Footnote Promotions: Check every verse where a Zohrab footnote was elevated into the main text (or left in the footnotes despite matching early witnesses).
	• Confirm that the promoted footnote is corroborated by SBLGNT, LXX, or the Peshitta against a secondary medieval/Latinized reading in MS 1508. Document the exact switch in the apparatus.
3. Check Bracketed Byzantine Readings: Remove brackets around words or clauses in the main text if those words are well-attested across the Armenian manuscript tradition as part of the 5th-century Arm2 revision. Reserve brackets strictly for late medieval interpolations lacking support in older Armenian manuscripts (e.g., Mark 16:9–20, John 7:53–8:11, or the Comma Johanneum in 1 John 5:7–8).
4. Update Apparatus Phrasing: Ensure apparatus notes clearly distinguish between:
	• 5th-century Arm1 survivals (readings matching the Syriac Peshitta or Old Syriac against Byzantine Greek).
	• 5th-century Arm2 standard readings (readings matching early Constantinopolitan Greek against Alexandrian SBLGNT).
	• 14th-century Cilician / MS 1508 innovations (readings in Zohrab's main body where his footnotes preserve the older Armenian text).

