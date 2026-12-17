# Incident response plan

**Status: draft / developer self-assessment; 2026-12-16; v0.1.**

**Trigger:** exposed credential, unsafe material, suspected unauthorized modification, vulnerable dependency or compromised CI.  
1. Record time, scope and reporter without copying sensitive content to public issues. 
2. Limit access or disable impacted workflow if needed; revoke/rotate exposed credentials through authorized provider settings.
3. Preserve relevant authorized logs and hashes privately; identify impacted commits and artifacts. Avoid deleting needed evidence.
4. Remediate via reviewed change; validate clean checkout and scans; restore approved operation.
5. Notify affected provider/partner through established channels. Contract/legal notification deadlines must be determined in the authorized environment; no assumed SLA.
6. Record sanitized outcome and POA&M. Run tabletop with owner and independent reviewer before sponsor testing.

No emergency contact or staffed SOC is claimed. Report via SECURITY.md.
