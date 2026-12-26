# UYEE sourcing tools

**Do both quotes buy the same thing?** This first worksheet covers PTFE hose assemblies. One supplier might quote a cut length of hose and another a finished assembly. Both lines could read “1000 mm” while describing different measurements.

## Start with the worksheet

1. Download [rfq.csv](rfq.csv). Keep a local copy. Enter one supplier response per offer column. Keep the field names and headers.
2. Ask each supplier to mark the two measurement points on the same drawing revision. Record the fittings at each end separately. A missing fitting price is an open question.
3. Write **pending** for unknowns, **0 confirmed** for a verified zero charge, and a reason for any inapplicable item.
4. Check scope and engineering requirements before comparing costs. Confirm the delivery point, number of releases, currency, and which charges are already included.

## Optional local check

Save [compare.py](compare.py) and [example.csv](example.csv) in one folder. With Python 3.8 or later, run the following from that folder. No extra packages or network access are needed.

~~~text
python compare.py example.csv
python compare.py rfq.csv
~~~

The fictional example compares a finished assembly with a hose-only offer. The length entries match. The line that matters is **Length reference | different entries**. Ask for a revised quote before treating the USD 4 unit difference as a saving.

The checker flags different text and common placeholders such as blank, pending, TBD and unknown. It ignores case and extra spaces. It cannot detect shared omissions written identically, interpret drawings, convert units, validate engineering limits, or rank suppliers. Verify every critical specification with a qualified engineer. Do not post confidential quotes, drawings, or buyer details in public issues.

## A question to send both suppliers

> Please mark the two points used to measure your quoted length on the attached drawing. Identify both end fittings, list any exclusions and confirm which charges recur if we split the order into two deliveries.

## Basis and scope

[UYEE Global’s hose assembly guide](https://uyeeglobal.com/ptfe-hose/) explains fittings and length conventions. [UYEE’s sourcing process](https://uyeeglobal.com/china-supply-chain-management/) describes written specification checks. UYEE Global Trading Pte. Ltd. provides sourcing services and has a commercial interest in the topic. All sample terms and figures are illustrative. Prepared with AI assistance. No customer records are included.

Version 1.0 · UYEE Global · No additional open-source license is granted.
