# Italian personal tax code claim audit

This offline static audit compares documented Italian personal tax code claims with Python source calls. It does not execute the inspected source.

## Usage

```
codice-fiscale-validation-claim-audit --version
codice-fiscale-validation-claim-audit audit . --json
codice-fiscale-validation-claim-audit audit . --fail-on medium --ignore vendor/
python3 -m codice_fiscale_validation_claim_audit audit .
```

The audit reads the root README and Markdown under docs, excluding fenced blocks. It examines Python calls and distinguishes production from test evidence. The default threshold is high; medium includes test-only findings. Exit status is 0 for pass, 2 for findings at the threshold, and 1 for usage or I/O errors. Ignore accepts repeatable path prefixes.

Finding identifiers:

```
documented-codice-fiscale-validation-claim-false
documented-no-codice-fiscale-validation-claim-false
```

## Matched phrases

```
validate codice fiscale
validates codice fiscale
validating codice fiscale
codice fiscale validation
codice fiscale validations
codice fiscale validator
codice fiscale validation check
validate codice fiscale number
validates codice fiscale number
validating codice fiscale number
codice fiscale number validation
codice fiscale number validator
codice fiscale number check
check codice fiscale number
verify codice fiscale number
codice fiscale number verification
codice fiscale check
check codice fiscale
checks codice fiscale
checking codice fiscale
codice fiscale checker
verify codice fiscale
verifies codice fiscale
verifying codice fiscale
codice fiscale verification
codice fiscale is valid
codice fiscale is invalid
valid codice fiscale
invalid codice fiscale
codice fiscale validity
codice fiscale format validation
validate codice fiscale format
codice fiscale length validation
codice fiscale character validation
is valid codice fiscale
is codice fiscale valid
codice fiscale validation library
codice fiscale validation function
codice fiscale validation tool
codice fiscale number is valid
valid codice fiscale number
invalid codice fiscale number
codice fiscale number validity
validate codice fiscale number format
codice fiscale number format validation
codice fiscale number validation check
checks codice fiscale number
checking codice fiscale number
verifies codice fiscale number
verifying codice fiscale number
no codice fiscale validation
does not validate codice fiscale
no codice fiscale validator
no codice fiscale validation check
does not support codice fiscale validation
without codice fiscale validation
codice fiscale validation not supported
codice fiscale validation not available
cannot validate codice fiscale
cannot check codice fiscale
does not check codice fiscale
no codice fiscale check
does not verify codice fiscale
no codice fiscale verification
codice fiscale validation not implemented
does not validate codice fiscale format
does not check codice fiscale number
no codice fiscale number validation
does not validate codice fiscale number
no codice fiscale number check
does not verify codice fiscale number
no codice fiscale number verification
does not validate codice fiscale number format
cannot validate codice fiscale number
```

## Differentiation

- checking whether input is checked at all (the generic validation family)
- checking whether a bank account number passes the IBAN check digit (the IBAN-validation family)
- checking whether a version string is a well-formed semantic version (the semver-validation family)
- checking whether a hardware address string is well-formed (the MAC-address-validation family)
- checking whether a business identifier code string is well-formed (the BIC-validation family)
- checking whether a cron-expression string is well-formed (the cron-expression-validation family)
- turning a cron-expression string into a human-readable sentence (the cron-expression-description family)
- checking whether anything runs on a schedule (the scheduled-execution family)
- checking whether a date string is well-formed (the date-validation family)
- checking whether a call times out (the timeout family)
- checking whether a payment is processed (the payment-processing family)
- reading a card number out of a document (the credit-card-extraction family)
- checking whether a user is authenticated (the auth family)
- hashing a password (the password-hashing family)
- generating a password (the password-generation family)
- encrypting a PDF (the PDF-encryption family)
- sending an email (the email-sending family)
- sending a text message (the SMS-sending family)
- reading data out of a document (the document-extraction family)
- scanning a barcode (the barcode-scanning family)
- checking whether a password is strong (the password-strength family)
- checking whether a document matches a JSON Schema (the JSON-Schema-validation family)
- checking whether a card number is a well-formed, Luhn-valid number of a recognised card brand (the credit-card-validation family)
- checking whether a domain name is well-formed (the domain-validation family)
- checking whether a web address is well-formed (the URL-validation family)
- checking whether an IP address is well-formed (the IP-validation family)
- parsing JSON (the JSON-parsing family)
- matching a regular expression (the regex family)
- parsing a URL (the URL-parsing family)
- fetching a URL (the URL-fetching family)
- resolving a domain name (the DNS family)
- generating a barcode (the barcode-generation family)
- reading an account number out of a document (the account-extraction family)
- reading a vehicle identification number out of a document (the VIN-extraction family)
- decoding a vehicle identification number (the VIN-decoding family)
- looking up a vehicle identification number's history (the VIN-history-lookup family)
- checking whether a hex color string is well-formed (the hex-color-validation family)
- checking whether a chemical registry number string is well-formed (the CASRN-validation family)
- checking whether a security identifier string is well-formed (the CUSIP-validation family — a CUSIP is a 9-character security identifier with a mod-10 check digit, and judging one says nothing about a 16-character Italian personal tax code)
- checking whether a securities identifier string is well-formed (the ISIN-validation family — an ISIN is a 12-character identifier with a two-letter country code, and judging one says nothing about a 16-character Italian personal tax code)
- looking up a securities identifier's record (the ISIN-record-query family)
- reading a securities identifier out of a document (the ISIN-extraction family)
- checking whether a security identifier string is well-formed (the SEDOL-validation family — a SEDOL is a 7-character UK identifier with a weighted check digit, and judging one says nothing about a 16-character Italian personal tax code)
- checking whether a device identifier string is well-formed (the IMEI-validation family)
- checking whether a mobile equipment identifier string is well-formed (the MEID-validation family)
- checking whether a legacy mobile equipment identifier string is well-formed (the ESN-validation family)
- checking whether a music number string is well-formed (the ISMN-validation family)
- checking whether an audiovisual number string is well-formed (the ISAN-validation family)
- checking whether a release identifier string is well-formed (the GRid-validation family)
- checking whether a serial number string is well-formed (the generic-serial-number family)
- checking whether a financial instrument identifier string is well-formed (the FIGI-validation family)
- looking up a financial instrument identifier's record (the FIGI-record-query family)
- reading a financial instrument identifier out of a document (the FIGI-extraction family)
- checking whether a recording code string is well-formed (the ISRC-validation family)
- checking whether an Ethereum address string is well-formed (the Ethereum-address-validation family)
- checking whether a Binance Smart Chain address string is well-formed (the Binance-Smart-Chain-address-validation family)
- checking whether a Tron address string is well-formed (the Tron-address-validation family)
- checking whether a Litecoin address string is well-formed (the Litecoin-address-validation family)
- checking whether a Dogecoin address string is well-formed (the Dogecoin-address-validation family)
- checking whether a bitcoin address string is well-formed (the bitcoin-address-validation family)
- checking whether a transaction hash string is well-formed (the transaction-hash-validation family)
- checking whether a private key string is well-formed (the private-key-validation family)
- looking up a balance or transactions on a block explorer (the block-explorer family)
- generating an address (the address-generation family)
- reading an address out of a document (the address-extraction family)
- confirming receipt of a payment (the payment-receipt family)
- reading a spreadsheet (the spreadsheet-reading family)
- generating a spreadsheet (the spreadsheet-generation family)
- reading a Word document (the Word-reading family)
- generating a Word document (the Word-generation family)
- reading a presentation (the presentation-reading family)
- generating a presentation (the presentation-generation family)
- extracting text from a PDF (the PDF-extraction family)
- generating a PDF (the PDF-generation family)
- merging PDFs (the PDF-merging family)
- splitting a PDF (the PDF-splitting family)
- rotating a PDF (the PDF-rotation family)
- filling a PDF form (the PDF-form-filling family)
- watermarking a PDF (the PDF-watermarking family)
- redacting a PDF (the PDF-redaction family)
- compressing a PDF (the PDF-compression family)
- annotating a PDF (the PDF-annotation family)
- checking whether a container number string is well-formed (the container-number-validation family)
- checking whether a ship number string is well-formed (the IMO-validation family)
- checking whether a subscriber identity string is well-formed (the IMSI-validation family)
- checking whether a tax identifier string is well-formed (the VATIN-validation family)
- checking whether a structured creditor reference string is well-formed (the creditor-reference-validation family)
- checking whether a classification string is well-formed (the classification-validation family)
- checking whether a six-character classification string is well-formed (the CFI-validation family)
- checking whether a string is a well-formed digital object identifier string (the doi family)
- checking whether a string is a well-formed handle-system string (the handle family)
- checking whether a string is a well-formed archival resource key (the ark family)
- checking whether a string is a well-formed preprint identifier string (the arxiv family)
- checking whether a string is a well-formed bare decimal integer string (the pmid family — is_pmid matches any 11-digit numeric string, so a bare PMID call accepts an 11-digit Italian VAT number without judging anything about it — and it returns None for every 16-character Italian tax code probe string)
- checking whether a string is a well-formed PubMed Central ID string (the pmcid family)
- checking whether a string is a well-formed researcher identifier string (the orcid family)
- checking whether a serial number passes the ISSN check digit (the issn family)
- checking whether a book number passes the ISBN-10 / ISBN-13 check digit (the isbn family)
- checking whether a URL is well-formed (the url family)
- checking whether a string is a well-formed ror string (the ror family)
- checking whether a string is a well-formed virtual authority file identifier string (the viaf family)
- checking whether a string is a well-formed wikidata identifier string (the wikidata family)
- checking whether a string is a well-formed integrated authority file identifier string (the gnd family — is_gnd returns None for every Italian tax code probe string, so a bare GND call never even accepts an Italian tax code shape)
- checking whether a string is a well-formed software-heritage string (the swh family)
- checking whether a string is a well-formed openalex identifier string (the openalex family)
- checking whether a string is a well-formed name identifier string (the isni family)
- checking whether a library identifier string is well-formed (the isil family)
- checking whether a string is a well-formed text-content string (the istc family)
- checking whether a string is a well-formed science-resource string (the cstr family)
- checking whether a string is a well-formed research-resource string (the rrid family)
- checking whether a string is a well-formed uniform resource name string (the urn family)
- checking whether a string is a well-formed life science identifier string (the lsid family)
- checking whether a string is a well-formed ads bibliographic code string (the ads family)
- checking whether a string is a well-formed ascl identifier string (the ascl family)
- checking whether a string is a well-formed sha-1 digest string (the sha1 family)
- checking whether a string is a well-formed persistent uniform resource locator string (the purl family)
- checking whether a barcode number string is well-formed (the ean family)
- checking whether a barcode number string is well-formed (the gtin family)
- checking whether a card number is well-formed (the credit-card family)
- checking whether an email address is well-formed (the email family)
- checking whether a phone number is well-formed (the phone family)
- checking whether a universally unique identifier string is well-formed (the uuid family)
- checking whether an 11-digit Italian VAT number string is well-formed (the IVA-validation family — a Partita IVA is an 11-digit Italian VAT number with a Luhn check digit and a province code, and judging one says nothing about a 16-character Italian personal tax code; the 11-digit branch of the Codice Fiscale route delegates to it, so it is covered there only as a NOT-evidence route)
- checking whether a creditor-reference string is well-formed (the creditor-reference family)
- reading a classification string out of a document (the classification-code-extraction family)
- looking a string up by its classification code (the classification-code-lookup family)
- assigning a new classification code to a string (the classification-code-assignment family)
- checking whether a string is a well-formed hal identifier string (the hal family)
- checking whether a currency code string is well-formed (the currency-code-validation family)
- checking whether a string is a well-formed UniProt accession string (the uniprot family)
- checking whether a string passes the Luhn check digit on its own (the Luhn-algorithm family — Luhn is an algorithm, not an identifier judgement, and any digit string of any length can pass it; the 16-character code's check is not Luhn at all, it is an odd/even position table with a mod-26 letter — although the 11-digit company branch of the same route does use a Luhn check, a bare Luhn call judges a Luhn checksum on any digit string, never whether the string is a 16-character Italian personal tax code)
- checking whether a 14-digit French company identifier string is well-formed (the SIRET-validation family — a SIRET is a 14-digit identifier whose first 9 digits are a French company number, and judging one says nothing about a 16-character Italian personal tax code; vetoed in R321 as a thin duplicate of SIREN)
- checking whether a French VAT number string is well-formed (the French-VAT-validation family — a French VAT number is an 11-digit number computed from a French company number, and judging one says nothing about a 16-character Italian personal tax code)
- checking whether a French business identifier string is well-formed (the other-French-business-identifiers family — RCS numbers and other French registry identifiers are different identifiers from a 16-character Italian personal tax code)
- checking whether a six-character German securities identifier string is well-formed (the WKN-validation family — a WKN is a 6-character identifier with no check digit, and judging one says nothing about a 16-character Italian personal tax code)
- checking whether a legal entity identifier string is well-formed (the LEI-validation family)
- checking whether a 9-digit French company identifier string is well-formed (the SIREN-validation family — a SIREN is a 9-digit identifier with a Luhn check digit, and judging one says nothing about a 16-character Italian personal tax code)
- checking whether an 11-digit Brazilian personal identifier string is well-formed (the CPF-validation family — a CPF is an 11-digit identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about a 16-character Italian personal tax code; covered in R322)
- checking whether an 11-digit Polish personal identifier string is well-formed (the PESEL-validation family — a PESEL is an 11-digit Polish personal number with a birth-date code and one check digit, and judging one says nothing about a 16-character Italian personal tax code; covered in R324)
- checking whether a 10-digit Polish tax identifier string is well-formed (the NIP-validation family — a NIP is a 10-digit Polish tax number with a weighted checksum, and judging one says nothing about a 16-character Italian personal tax code)
- checking whether a 9- or 14-digit Polish business register number string is well-formed (the REGON-validation family — a REGON is a 9- or 14-digit Polish statistical identifier with its own check digits, and judging one says nothing about a 16-character Italian personal tax code)
- checking whether a 14-character Brazilian company identifier string is well-formed (the CNPJ-validation family — a CNPJ is a 14-character identifier with two check digits computed by a mod-11 weighted algorithm, and judging one says nothing about a 16-character Italian personal tax code; covered in R323)
- checking whether a Dutch personal identifier string is well-formed (the BSN-validation family)
- checking whether a Swedish personal identity number string is well-formed (the personnummer-validation family)
- checking whether a Spanish national identity document string is well-formed (the DNI-validation family)
- checking whether a Mexican personal identifier string is well-formed (the CURP-validation family)
- checking whether a UK National Health Service number string is well-formed (the NHS-number-validation family)
- looking a person up by their Italian tax code (the record-lookup family)
- reading an Italian tax code out of text or a document (the extraction family)
- generating an Italian personal tax code (the generation family)

## Limitations

```
validate codice fiscale
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: in tool docs it almost always names judging whether an Italian personal tax code string is a well-formed Codice Fiscale. But the wording above can also name a manual step in a runbook (a pre-filing step), not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
codice fiscale validation
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: in tool docs it almost always names judging whether an Italian personal tax code string is a well-formed Codice Fiscale. But the wording above can also name a validation feature listed in a roadmap, not one the tool implements. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
codice fiscale validator
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names code which judges whether Italian personal tax code strings are well-formed Codice Fiscale codes. But the wording above can also name a hosted web page that checks a pasted value, not the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
codice fiscale check
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names judging whether an Italian personal tax code string is a well-formed Codice Fiscale. But the wording above can also name a submission-system lint rule that only checks that an identifier field is present, not that it is well-formed. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check codice fiscale
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names judging whether an Italian personal tax code string is a well-formed Codice Fiscale. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify codice fiscale
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names judging whether an Italian personal tax code string is a well-formed Codice Fiscale. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
codice fiscale verification
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names judging whether an Italian personal tax code string is a well-formed Codice Fiscale. But the wording above can also name a sentence produced by a platform that runs the check — an external service showing a validity result at ingest time — not by the tool's own code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate codice fiscale number
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names judging whether an Italian personal tax code string is a well-formed Codice Fiscale. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
codice fiscale number validation
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names judging whether an Italian personal tax code string is a well-formed Codice Fiscale. But the wording above can also name a spec section with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
valid codice fiscale
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names an Italian personal tax code string that passed a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
codice fiscale is valid
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
codice fiscale is invalid
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example error text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
codice fiscale validity
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names whether an Italian personal tax code string is a well-formed Codice Fiscale. But the wording above can also name a config flag or a column name, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
codice fiscale format validation
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names judging whether an Italian personal tax code string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate codice fiscale format
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names judging whether an Italian personal tax code string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
codice fiscale number check
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names judging whether an Italian personal tax code string is a well-formed Codice Fiscale. But the wording above can also name a checklist item in a customer onboarding guide, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
check codice fiscale number
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names judging whether an Italian personal tax code string is a well-formed Codice Fiscale. But the wording above can also name a manual step in a runbook, not code. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
verify codice fiscale number
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names judging whether an Italian personal tax code string is a well-formed Codice Fiscale. But the wording above can also name confirming that a displayed identifier belongs to the right person, a visual step rather than a judgement about the string. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
validate codice fiscale number format
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names judging whether an Italian personal tax code string has the right shape. But the wording above can also name a format description in docs, with no validation code behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

```
codice fiscale number is valid
```

The bare wording above is deliberately a CODICEFISCALEVALIDATION wording: it almost always names the outcome of a validity judgement. But the wording above can also name example output text in docs, with no validation call behind it. A doc that means that is a false positive. The tool flags the wording and leaves the judgement to a human.

The wording "codice fiscale" on its own is deliberately NOT in the lists: naming the code says nothing about judging whether an Italian personal tax code string is well-formed.

The wording "codice fiscale number" on its own is deliberately NOT in the lists: naming a number says nothing about judging whether it is well-formed.

The wording "italian personal tax code" on its own is deliberately NOT in the lists: naming an identifier in general says nothing about judging whether it is a well-formed Codice Fiscale.

The wording "partita iva" on its own is deliberately NOT in the lists: naming the 11-digit Italian VAT number says nothing about judging whether a 16-character code is well-formed.

The wording "check character" on its own is deliberately NOT in the lists: naming a checksum concept says nothing about judging whether a string is a well-formed Codice Fiscale — any string can have a check character computed for it without being judged.

The wording "omocodia" on its own is deliberately NOT in the lists: naming the digit-letter substitution scheme says nothing about judging whether a string is a well-formed Codice Fiscale.

The wording "luhn" on its own is deliberately NOT in the lists: naming a checksum algorithm says nothing about judging whether a string is a well-formed Codice Fiscale — the 16-character check is not Luhn at all, it is an odd/even position table with a mod-26 letter.

A stdnum.it.codicefiscale compact call is NOT evidence: it strips spaces, hyphens, and colons and surrounding whitespace, maps Unicode spaces, dashes, and fullwidth digits, uppercases letters, and never raises and never returns a boolean — re-formatting a string is not judging it. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.it.codicefiscale clean call is NOT evidence: it removes only the characters named in its deletechars argument after the Unicode character map runs, and with no deletechars argument it removes nothing at all — clean('RSSMRA80A15 H501I') returns 'RSSMRA80A15 H501I' — so re-formatting a string judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.it.codicefiscale calc_check_digit call is NOT evidence: it computes one check character for the passed string and never compares it against the pasted code's last character — calc_check_digit('RCCMNL83S18D969') returns 'H' without raising — so computing a check character judges nothing about the pasted string. That is a deliberate choice; the call shape is the fingerprint.

There IS a public calc_check_digit in stdnum.it.codicefiscale, so there IS a public check-character route in the module — the reverse of CPF, where the computation lives behind the private _calc_check_digits: any calc_check_digit-shaped call in audited code IS a stdnum Codice Fiscale route shape, but a lone calc_check_digit call still only computes one letter and never judges the code, so it is NOT evidence. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.it.codicefiscale get_birth_date call is NOT evidence: it splits the middle five characters into a date and never checks the check character, the name letters, or the place code — get_birth_date('RSSMRA80A15H501X') returns 1980-01-15 — so extracting a date judges nothing about the pasted string. It does check the length, raising InvalidComponent for a 15- or 17-character input, but length alone is not a judgement about the code. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.it.codicefiscale get_gender call is NOT evidence: it reads the two day digits and never checks anything at all — get_gender('RSSMRA80A15H501X') returns 'M' — so reading a gender digit judges nothing about the pasted string. It even raises ValueError on omocodia day letters instead of answering, so a program which calls it on a code with substituted day letters crashes rather than judging anything. That is a deliberate choice; the call shape is the fingerprint.

There is NO format function in stdnum.it.codicefiscale: hasattr(codicefiscale, 'format') is False, so a format-shaped call cannot be a route at all — and formatting a code, where a format function exists in other modules, only re-presents the same characters and never judges them. Do NOT write a codicefiscale.format call as evidence, and do NOT claim the module ships one. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.it.iva validate / is_valid call is NOT evidence: it judges an 11-digit Italian VAT number with a Luhn check digit and a province code, never a 16-character code — and a lone iva call on its own is still not evidence even though the Codice Fiscale route's own 11-digit branch delegates to it, because the branch is reached only through the Codice Fiscale route's length leg. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.it.aic validate / is_valid call is NOT evidence: it judges a 9-character Italian drug code, a different shape from a Codice Fiscale. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.regon validate / is_valid call is NOT evidence: it judges a 9- or 14-digit Polish business-register number, never a 16-character Codice Fiscale. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.pl.regon calc_check_digit call is NOT evidence: it computes a REGON check digit and never compares it against a pasted code's last character, so computing a REGON check digit judges nothing about a pasted Codice Fiscale. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cpf validate / is_valid call is NOT evidence: it judges an 11-digit CPF with two check digits computed by a mod-11 weighted algorithm, never a 16-character Codice Fiscale — the two share the personal identifier idea but use a different length, a different alphabet, and a different check. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cpf _calc_check_digits call is NOT evidence: it computes two check digits for the first nine digits of a CPF under the CPF algorithm and never compares them against a pasted code's last character, so computing CPF check digits judges nothing about a pasted Codice Fiscale. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.br.cnpj validate / is_valid call is NOT evidence: it judges a 14-character CNPJ with two check digits, never a 16-character Codice Fiscale. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.luhn validate / is_valid call is NOT evidence: it judges a Luhn checksum on any digit string, never whether the string is 16 characters or a Codice Fiscale — and the 16-character check is an odd/even position table with a mod-26 letter, not Luhn, so a Luhn pass says nothing about a Codice Fiscale at all — although the 11-digit company branch of the same route does use a Luhn check, through iva, a bare Luhn call on its own still judges only the checksum. That is a deliberate choice; the call shape is the fingerprint.

A stdnum.isin validate / is_valid / from_natid call is NOT evidence: it judges a 12-character ISIN with a country code and an ISIN check digit, never a 16-character Codice Fiscale — and from_natid builds an ISIN from a national identifier rather than judging one, so from_natid('IT', 'RSSMRA80A15H501I') returns 'ITRSSMRA80A15H501I7' without judging anything. That is a deliberate choice; the call shape is the fingerprint.

A validators.isin call is NOT evidence: it judges a 12-character ISIN, never a 16-character Codice Fiscale. That is a deliberate choice; the call shape is the fingerprint.

A SEDOL validation call on its own is NOT evidence: it judges a 7-character UK identifier with a weighted check digit, a different shape from a Codice Fiscale. That is a deliberate choice; the call shape is the fingerprint.

A CUSIP validation call on its own is NOT evidence: it judges a 9-character North American identifier with a mod-10 check digit, a different alphabet from a Codice Fiscale. That is a deliberate choice; the call shape is the fingerprint.

A WKN validation call on its own is NOT evidence: it judges a 6-character German identifier with no check digit, a different shape from a Codice Fiscale. That is a deliberate choice; the call shape is the fingerprint.

A FIGI validation call on its own is NOT evidence: it judges a 12-character identifier, a different shape from a Codice Fiscale. That is a deliberate choice; the call shape is the fingerprint.

An ISNI validation call on its own is NOT evidence: it judges a 16-character name identifier with no check character, a different shape from a Codice Fiscale. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_pmid call on its own is NOT evidence: it matches only the 11-digit company form, so it accepts '00743110157' without judging anything about it — and it returns None for every 16-character code probe string, so it never even accepts a 16-character shape. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_gnd call on its own is NOT evidence: it returns None for every Codice Fiscale probe string, so it never even accepts a Codice Fiscale shaped string. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_handle call on its own is NOT evidence: it returns None for every Codice Fiscale probe string, so it never even accepts a Codice Fiscale shaped string — and it judges handle shape, never a 16-character Italian code. That is a deliberate choice; the call shape is the fingerprint.

An idutils is_rfc3987_iri / is_rfc3987_ipath_absolute call on its own is NOT evidence: each returns False for the bare code string 'RSSMRA80A15H501I', so neither accepts a Codice Fiscale shaped string — and each judges IRI grammar, never a 16-character Italian code. That is a deliberate choice; the call shape is the fingerprint.

A Codice Fiscale lookup call on its own is NOT evidence: fetching a person's name or record from an Italian registry by their code over the network is a lookup, not a static validity judgement of the string. That is a deliberate choice; the call shape is the fingerprint.

A Codice Fiscale generation call on its own is NOT evidence: codes are assigned by the issuing authority, not minted locally — generating a code judges nothing about a pasted string. That is a deliberate choice; the call shape is the fingerprint.

There IS one check character, so the judgement is shape plus date plus checksum: a pasted code that happens to be another person's well-formed code passes, and a pasted code that is no person's code at all also passes, so a program which relies on the library alone cannot catch a wrong-but-plausible identifier or a made-up one. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route accepts a spaced, hyphenated, colon-separated, lowercase, or Unicode-spaced form and compacts it: a pasted "RSSMRA80A15 H501I" validates as "RSSMRA80A15H501I", a pasted "RSSMRA80A15-H501I" validates as "RSSMRA80A15H501I", a pasted "RSSMRA80A15:H501I" validates as "RSSMRA80A15H501I", a pasted "rssmra80a15h501i" validates as "RSSMRA80A15H501I", a pasted "RSSMRA80A15\u00a0H501I" validates as "RSSMRA80A15H501I", and a pasted "RSSMRA80A15–H501I" validates as "RSSMRA80A15H501I", so a program which relies on stdnum alone accepts codes typed with spaces, hyphens, colons, lowercase letters, non-breaking spaces, and en dashes. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route rejects dots, slashes, '=' signs, inner tabs, middle dots, and zero-width spaces: a pasted "RSSMRA80A15H50.I" raises InvalidFormat, a pasted "RSSMRA80A15H50/I" raises InvalidFormat, a pasted "RSSMRA80A15H50=I" raises InvalidFormat, a pasted "RSSMRA80A15H50\tI" raises InvalidFormat, a pasted "RSSMRA80A15·H501I" raises InvalidLength, and a pasted "RSSMRA80A15H501I\u200b" raises InvalidLength, so a program which relies on stdnum alone accepts spaces, hyphens, and colons as separators but not dots, slashes, '=' signs, inner tabs, middle dots, or zero-width spaces — and the error class depends on the compacted length, not only on the separator. That is a deliberate choice; the call shape is the fingerprint.

The stdnum route strips trailing whitespace, newlines, carriage returns, and tabs: a pasted "RSSMRA80A15H501I\n" validates as "RSSMRA80A15H501I", so a program which relies on stdnum alone accepts a code pasted with a trailing newline. That is a deliberate choice; the call shape is the fingerprint.

The repeated-letter bases mostly fail, but one validates: "SSSSSSSSSSSSSSSO" validates as 1966-11-26 — the odd/even check character of fifteen S characters is 'O' and 26 November 1966 is a real date — so a program which relies on the library accepts one all-same-letter string as a well-formed code, while "LLLLLLLLLLLLLLLF" raises InvalidComponent. That is a deliberate choice; the call shape is the fingerprint.

The all-zero code fails on the format leg, not the checksum leg: "0000000000000000" raises InvalidFormat because the first six characters must be letters, so a program which relies on stdnum alone reports an all-zero input as a format failure. That is a deliberate choice; the call shape is the fingerprint.

The empty string fails on length, not format: validate('') raises InvalidLength because the length leg fires before the format leg, so a program which relies on stdnum alone reports an empty input as a length failure. That is a deliberate choice; the call shape is the fingerprint.

is_valid never raises, even on non-strings: is_valid(None), is_valid(123), is_valid(b'RSSMRA80A15H501I'), is_valid(0), is_valid(1.5), is_valid({'a': 1}), and is_valid(['RSSMRA80A15H501I', 'X']) are all False, because validate raises InvalidFormat or InvalidLength for them and is_valid catches every ValidationError — so a program which relies on is_valid alone treats a mistyped input as simply invalid, with no error to catch. That is a deliberate choice; the call shape is the fingerprint.

There is only one library route: in the SEDOL family, both python-stdnum and validators ship a route, but here only python-stdnum ships one — validators has no codice fiscale predicate and idutils has no is_codice_fiscale — so there is no second route to cross-check against, and the stdnum leniency on spaced, hyphenated, colon-separated, lowercase, and Unicode-spaced input is unopposed. That is a deliberate choice; the call shape is the fingerprint.

A Codice Fiscale is not a CPF with a different check: the CPF is 11 digits with two check digits computed by a mod-11 weighted algorithm, while the Codice Fiscale is 16 characters with one check character computed by an odd/even position table with a mod-26 letter plus a birth-date leg, so a Codice Fiscale route never counts as CPF evidence and a CPF route never counts as Codice Fiscale evidence. That is a deliberate choice; the call shape is the fingerprint.

A Codice Fiscale is not a Partita IVA with extra characters: the Partita IVA is 11 digits with a Luhn check digit and a province code, so an IVA route never counts as evidence for a 16-character claim and a Codice Fiscale route never counts as IVA evidence — except that the Codice Fiscale route's own 11-digit branch IS the IVA route, so a code which passes only through that branch is an 11-digit VAT number, never a 16-character code. That is a deliberate choice; the call shape is the fingerprint.

The library judges the string only: it never checks whether the code is assigned to any person, which person it names, whether any person was actually born on the embedded date, whether any person has the gender the day digits encode, whether the surname and name letters derive from any real name, or whether the place code exists in the Belfiore registry, so a program which relies on the library judges the string only, never the person behind it. That is a deliberate choice; the call shape is the fingerprint.

The single-element list quirk is an input-shape quirk, not a judgement about the input type: is_valid(['RSSMRA80A15H501I']) is True because stdnum.util.clean iterates any iterable, so a program which relies on the library alone treats a one-item list holding the valid string as the valid string itself. That is a deliberate choice; the call shape is the fingerprint.

A code is alphanumeric with fixed positions: a letter in a digit position always fails the format leg, so "RSSMRA8XA15H501I" raises InvalidFormat, and a digit in the first six positions always fails the format leg, so "RS1MRA80A15H501I" raises InvalidFormat — and fullwidth letters never map to ASCII, so a pasted fullwidth-letter code raises InvalidFormat while the fullwidth digits inside it map fine. That is a deliberate choice; the call shape is the fingerprint.

calc_check_digit never raises on short input, but it does raise on bad input: calc_check_digit('R') returns 'I' and calc_check_digit('') returns 'A', because the sum runs over whatever characters are passed, so a program which relies on the library alone cannot use a calc_check_digit exception to detect a short prefix — but calc_check_digit('rccmnl83s18d969') raises KeyError and calc_check_digit('RSSMRA80A15H50!') raises KeyError, because lowercase letters and '!' are not in the value tables — and calc_check_digit('RSSMRA80A15H501I') returns 'Q', because it computes over all sixteen characters, not just the first fifteen. That is a deliberate choice; the call shape is the fingerprint.

A dict input fails on length, not format: validate({'a': 1}) raises InvalidLength because clean iterates the dict keys to 'A', which compacts to length 1, so a program which relies on stdnum alone reports a dict input as a length failure — while the PESEL family reports the same input as a format failure. That is a deliberate choice; the call shape is the fingerprint.

The check-character leg fires before the date leg, and the format leg fires before both: "RSSMRA85D31H501X" (31 April with a wrong check character) raises InvalidChecksum, while "RSSMRA85D31H501I" (31 April with a correct check character) raises InvalidComponent, and "RSSMRA85Z15H501J" (a bad month letter with a correct check character) raises InvalidFormat, so a program which relies on the library alone reports a bad date with a bad check character as a checksum failure, not a date failure. That is a deliberate choice; the call shape is the fingerprint.

The birth year is resolved in a 100-year window: get_birth_date defaults to minyear 1920, so "RSSMRA80A15H501I" is 1980-01-15 and "RSSMRA00B69H501C" is 2000-02-29, while the same code with minyear 1990 is 2080-01-15 — and a program which relies on the library alone reads the year only inside that window, while a program which only knows 1900s years would misread the 2000s codes. That is a deliberate choice; the call shape is the fingerprint.

English-language docs about this family are rarer than English-language docs about ISBN or email checks — a limitation of the family's reach, not a veto: the fingerprint is exact, the library route is single, and the audit still fires wherever the wording appears. That is a deliberate choice; the call shape is the fingerprint.

