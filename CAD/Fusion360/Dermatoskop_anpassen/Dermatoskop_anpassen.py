# Dermatoskop anpassen - Fusion-Skript
# Eingabedialog fuer die wichtigsten Masse (Akku, Kamera, LED, Platine, Tubus).
# Setzt die Benutzerparameter des aktiven parametrischen Modells (Dermatoskop v5 und Varianten),
# berechnet abgeleitete Groessen (Bohrungen, Akku-Klemmrippen mit Druckzugabe, LED-Rasthaken), baut neu auf
# und exportiert auf Wunsch STEP/STL je Druckteil.
# Das Dokument wird NICHT gespeichert. Rueckgaengig: Strg/Cmd+Z oder Dokument ohne Speichern schliessen.

import adsk.core, adsk.fusion, traceback, os, datetime

app = adsk.core.Application.get()
ui = app.userInterface
CMD_ID = 'Dermatoskop_anpassen_cmd'
handlers = []

# (id, Parameter oder None fuer reine Rechengroesse, Beschriftung, Tooltip)
GROUPS = [
    ('Akku (18650)', [
        ('Akku_D', 'Akku_D', 'Akku-Durchmesser', 'Mit Messschieber gemessen, inkl. Folie.'),
        ('Akku_L', 'Akku_L', 'Akku-Laenge', 'Schachtboden wandert mit, Griff wird entsprechend laenger.'),
        ('Akku_Wulst_L', 'Akku_Wulst_L', 'Freistich Akkukabel (Laenge)', 'Ab Schachtanfang ohne Huelse und ohne Klemmrippen, damit die seitlich austretenden Akkukabel Platz haben. Die Klemmrippen beginnen erst danach.'),
    ]),
    ('Kamera', [
        ('Kamera_Modul', 'Kamera_Modul', 'Kameramodul Kantenlaenge', 'Gemessene Kante der quadratischen Platine.'),
        ('Kamera_Bohrung_D', 'Kamera_Bohrung_D', 'Objektivbohrung', 'Durchmesser der Bohrung fuer das Objektiv.'),
    ]),
    ('LED (5 mm)', [
        ('LED_D', 'LED_D', 'LED-Koerper Durchmesser', 'Gemessen knapp unter dem Kragen.'),
        ('LED_Kragen_D', 'LED_Kragen_D', 'Kragen-Durchmesser', 'Gemessen am Kragen (Rand am Beinchen-Ende).'),
        ('LED_Kragen_H', 'LED_Kragen_H', 'Kragen-Hoehe', 'Dicke des Kragens.'),
    ]),
    ('Platine XIAO', [
        ('XIAO_L', 'XIAO_L', 'Platinenlaenge', ''),
        ('XIAO_B', 'XIAO_B', 'Platinenbreite', 'Wangen wandern mit.'),
        ('XIAO_Platine_Dicke', 'XIAO_Platine_Dicke', 'Platinendicke', 'Riegel wandert mit.'),
    ]),
    ('Tubus', [
        ('Tubus_Laenge', 'Tubus_Laenge', 'Tubuslaenge', 'Von Stutzen-Oberkante bis Hautseite; Lichtfallen-Anzahl passt sich an.'),
    ]),
]

# Spiele und Vorspannungen bleiben wie im erprobten Modell (Stand 2026-12-11) und werden NICHT abgefragt.
# Eingegeben werden nur Messmasse; Bohrungen, Taschen und Klemmungen werden daraus mit diesen Werten berechnet.
FIXED = {
    'Akku_Spiel_R': 0.5,          # Akkubohrung = Akku_D + 1,0
    'Klemm_Zugabe': 0.2,          # Klemmrippen-Durchmesser = Akku_D + 0,2 (hat bei 18,5 gepasst)
    'Kamera_Spiel': 0.3,          # Kameratasche = Modul + 0,6
    'Federzunge_Ueberstand': 0.5, # Federzungen-Vorspannung 0,2 mm
    'Kamera_X': 0.0,              # Kamera mittig
    'LED_Bohrung_Spiel': 0.2,     # LED-Bohrung = LED_D + 0,2
    'LED_Rast_Uebergriff': 0.25,  # Rastnase greift 0,25 mm ueber den Kragen
}
FIXED_PARAMS = ('Akku_Spiel_R', 'Kamera_Spiel', 'Federzunge_Ueberstand', 'Kamera_X', 'LED_Bohrung_Spiel')


# Zulaessige Bereiche (mm). In Fusion getestet (2026-12-09, LED-Rasthaken 2026-12-11): an den Grenzen baut das Modell fehlerfrei auf,
# kein Teil zerfaellt, keine neuen Ueberschneidungen zwischen den Teilen, Topologie der Teile unveraendert.
LIMITS = {
    'Akku_D': (17.5, 19.0), 'Akku_L': (60.0, 70.0), 'Akku_Spiel_R': (0.2, 1.0), 'Klemm_Zugabe': (0.0, 0.6),
    'Akku_Wulst_L': (20.0, 45.0),
    'Kamera_Modul': (7.65, 8.5), 'Kamera_Spiel': (0.12, 0.5), 'Kamera_Bohrung_D': (6.0, 7.6),
    'Kamera_X': (-1.0, 1.0), 'Federzunge_Ueberstand': (0.2, 0.65),
    'LED_D': (4.7, 5.3), 'LED_Bohrung_Spiel': (0.1, 0.4),
    'LED_Kragen_D': (5.5, 6.0), 'LED_Kragen_H': (0.6, 1.6), 'LED_Rast_Uebergriff': (0.1, 0.4),
    'XIAO_L': (20.5, 21.5), 'XIAO_B': (17.5, 18.2), 'XIAO_Platine_Dicke': (1.0, 1.6),
    'Tubus_Laenge': (40.0, 60.0),
}
# Bereiche fuer kombinierte Groessen (mm)
COMBO = {
    'Akkubohrung': (18.0, 21.0), 'Rippenhoehe': (0.1, 0.9), 'Kameratasche': (8.25, 9.1),
    'Vorspannung': (0.05, 0.4), 'LED-Bohrung': (5.0, 5.6), 'LED-Kragenauflage': (0.3, 1.0), 'LED-Rastnase innen': (5.0, 5.8),
}
WULST_ZUGABE = 0.05  # Wulst-Freiraum schneidet die Akkuhuelse komplett weg (+0,05 mm)


def fmt(x):
    return ('%.2f' % x).rstrip('0').rstrip('.').replace('.', ',')


def check_combo(name, val, err):
    lo, hi = COMBO[name]
    if val < lo - 1e-6 or val > hi + 1e-6:
        err.append('%s %s mm ausserhalb %s bis %s mm' % (name, fmt(val), fmt(lo), fmt(hi)))


def mm(p):
    return p.value * 10.0


def current_values(design):
    """Aktuelle Werte (mm) aller Eingaben, die es im Modell gibt."""
    up = design.userParameters
    v = {}
    for _, items in GROUPS:
        for iid, pname, _, _ in items:
            if pname and up.itemByName(pname):
                v[iid] = mm(up.itemByName(pname))
    if all(up.itemByName(n) for n in ('Akku_Spiel_R', 'Federrippe_Ueberstand')):
        v['Klemm_Zugabe'] = 2 * mm(up.itemByName('Akku_Spiel_R')) - 2 * mm(up.itemByName('Federrippe_Ueberstand'))
    return v


def derive(v, design=None):
    """Abgeleitete Parameter aus den Eingaben. Gibt (params, info, fehler) zurueck."""
    params, info, err = {}, [], []
    v = dict(v)
    for k, val in FIXED.items():
        v[k] = val
    for k in FIXED_PARAMS:
        params[k] = FIXED[k]
    info.append('Spiele und Vorspannungen wie im erprobten Modell (nicht einstellbar)')
    if 'LED_D' in v and 'LED_Kragen_D' in v:
        # gleiche Rastnase wie im Modell; nur falls der Kragen sehr schmal ist, wird der Uebergriff begrenzt
        ueb = min(FIXED['LED_Rast_Uebergriff'], (v['LED_Kragen_D'] - v['LED_D'] - FIXED['LED_Bohrung_Spiel']) / 2)
        v['LED_Rast_Uebergriff'] = ueb
        params['LED_Rast_Uebergriff'] = ueb
        if ueb < 0.1 - 1e-6:
            err.append('LED-Kragen zu schmal fuer die Rastnase (Kragen-Durchmesser mindestens LED-Koerper + 0,5 mm)')
    for _, items in GROUPS:
        for iid, pname, label, _ in items:
            if pname and iid in v:
                params[pname] = v[iid]
            if iid in v and iid in LIMITS:
                lo, hi = LIMITS[iid]
                if v[iid] < lo - 1e-6 or v[iid] > hi + 1e-6:
                    err.append('%s %s mm ausserhalb %s bis %s mm' % (label, fmt(v[iid]), fmt(lo), fmt(hi)))
    if 'Akku_D' in v and 'Akku_Spiel_R' in v and 'Klemm_Zugabe' in v:
        bohrung = v['Akku_D'] + 2 * v['Akku_Spiel_R']
        klemm = v['Akku_D'] + v['Klemm_Zugabe']
        ueb = (bohrung - klemm) / 2
        params['Federrippe_Ueberstand'] = ueb
        info.append('Akkubohrung %.2f mm, Rippen-Klemmdurchmesser %.2f mm (Rippen %.2f mm hoch)' % (bohrung, klemm, ueb))
        check_combo('Akkubohrung', bohrung, err)
        check_combo('Rippenhoehe', ueb, err)
        huelse = 1.85
        if design and design.userParameters.itemByName('Akkuhuelse_Wand'):
            huelse = mm(design.userParameters.itemByName('Akkuhuelse_Wand'))
        params['Akku_Wulst_R'] = bohrung / 2 + huelse + WULST_ZUGABE
        info.append('Freistich Akkukabel Radius %.2f mm (Huelse und Klemmrippen dort entfernt)' % params['Akku_Wulst_R'])
    if 'Kamera_Modul' in v and 'Kamera_Spiel' in v:
        info.append('Kameratasche %.2f mm' % (v['Kamera_Modul'] + 2 * v['Kamera_Spiel']))
        check_combo('Kameratasche', v['Kamera_Modul'] + 2 * v['Kamera_Spiel'], err)
        anschlag = None
        if design and design.userParameters.itemByName('Kamera_Anschlag'):
            anschlag = mm(design.userParameters.itemByName('Kamera_Anschlag'))
        if anschlag is not None and 'Federzunge_Ueberstand' in v:
            vs = v['Federzunge_Ueberstand'] + anschlag - 2 * v['Kamera_Spiel']
            info.append('Federzungen-Vorspannung %.2f mm' % vs)
            check_combo('Vorspannung', vs, err)
        if anschlag is not None and 'Federzunge_Ueberstand' in v and 'Kamera_X' in v and 'Kamera_Bohrung_D' in v:
            T = v['Kamera_Modul'] + 2 * v['Kamera_Spiel']
            r = v['Kamera_Bohrung_D'] / 2
            zunge = v['Kamera_X'] - T / 2 + v['Federzunge_Ueberstand']   # Spitze Federzunge (-X)
            stopp = v['Kamera_X'] + T / 2 - anschlag                      # Anschlag (+X)
            if zunge > -r - 0.02:
                err.append('Objektivbohrung zu gross fuer dieses Kameramodul (Federzunge ragt hinein)')
            if stopp < r + 0.02:
                err.append('Objektivbohrung zu gross fuer dieses Kameramodul (Anschlag ragt hinein)')
    if 'LED_D' in v:
        if 'LED_Bohrung_Spiel' in v:
            info.append('LED-Bohrung %.2f mm' % (v['LED_D'] + v['LED_Bohrung_Spiel']))
            check_combo('LED-Bohrung', v['LED_D'] + v['LED_Bohrung_Spiel'], err)
        if all(k in v for k in ('LED_Bohrung_Spiel', 'LED_Kragen_D', 'LED_Rast_Uebergriff')):
            bohr = v['LED_D'] + v['LED_Bohrung_Spiel']
            nase = v['LED_Kragen_D'] - 2 * v['LED_Rast_Uebergriff']
            info.append('LED-Kragen liegt %.2f mm je Seite auf, Rastnase innen %.2f mm' % ((v['LED_Kragen_D'] - bohr) / 2, nase))
            check_combo('LED-Kragenauflage', v['LED_Kragen_D'] - bohr, err)
            check_combo('LED-Rastnase innen', nase, err)
            if nase < bohr - 1e-6:
                err.append('Rastnase ragt in die LED-Bohrung: Kragen-Durchmesser - 2 x Uebergriff muss mindestens LED_D + Bohrungsspiel sein')
    return params, info, err


def health(design):
    bad = []
    tl = design.timeline
    for i in range(tl.count):
        it = tl.item(i)
        if it.isSuppressed:
            continue  # unterdrueckte Features (z.B. alte LED-Quetschrippen) zaehlen nicht
        if it.healthState != adsk.fusion.FeatureHealthStates.HealthyFeatureHealthState:
            try:
                nm = it.entity.name
            except Exception:
                nm = it.name
            bad.append('%s: %s' % (nm, (it.errorOrWarningMessage or '')[:100]))
    return bad


PARTS_SKIP = ('Referenz',)


def snapshot(design):
    """Zustand der Druckteile: Koerperzahl, Flaechenzahl, Ueberschneidungen untereinander."""
    tb = adsk.fusion.TemporaryBRepManager.get()
    comps = [o.component for o in design.rootComponent.occurrences
             if not any(k in o.component.name for k in PARTS_SKIP) and o.component.bRepBodies.count]
    st = {'nb': {}, 'fc': {}, 'inter': {}}
    for c in comps:
        st['nb'][c.name] = c.bRepBodies.count
        st['fc'][c.name] = c.bRepBodies.item(0).faces.count
    for i in range(len(comps)):
        for j in range(i + 1, len(comps)):
            a, b = comps[i], comps[j]
            try:
                A = tb.copy(a.bRepBodies.item(0))
                tb.booleanOperation(A, tb.copy(b.bRepBodies.item(0)), adsk.fusion.BooleanTypes.IntersectionBooleanType)
                v = A.volume * 1000 if A.faces.count else 0.0
            except Exception:
                v = 0.0
            st['inter'][a.name + ' / ' + b.name] = v
    return st


def compare(before, after, tubus_changed):
    probs = []
    for n, cnt in after['nb'].items():
        if cnt != 1:
            probs.append('%s besteht aus %d Koerpern' % (n, cnt))
    for n, f in after['fc'].items():
        if n in before['fc'] and f != before['fc'][n] and not ('Lichttubus' in n and tubus_changed):
            probs.append('%s: Form hat sich grundlegend veraendert (%d statt %d Flaechen)' % (n, f, before['fc'][n]))
    for k, v in after['inter'].items():
        if v > before['inter'].get(k, 0.0) + 0.05:
            probs.append('Teile ueberschneiden sich: %s (%.2f mm3)' % (k, v))
    return probs


def apply_checked(design, params):
    """Setzt Parameter, prueft das Ergebnis und setzt bei Problemen alles zurueck.
    Gibt (changed, probleme, zurueckgesetzt) zurueck."""
    up = design.userParameters
    old = {n: up.itemByName(n).expression for n in params if up.itemByName(n)}
    before = snapshot(design)
    changed = apply_params(design, params)
    if not changed:
        return changed, [], False
    probs = health(design)
    if not probs:
        probs = compare(before, snapshot(design), any(c.startswith('Tubus_Laenge') for c in changed))
    if probs:
        for n, e in old.items():
            if up.itemByName(n).expression != e:
                up.itemByName(n).expression = e
        adsk.doEvents()
        return changed, probs, True
    return changed, [], False


def apply_params(design, params):
    """Setzt nur geaenderte Parameter (in einem Rutsch, falls Fusion es kann). Gibt Liste der Aenderungen zurueck."""
    up = design.userParameters
    changed, plist, vlist = [], [], []
    for name, val in params.items():
        p = up.itemByName(name)
        if not p:
            continue
        if abs(mm(p) - val) < 1e-6:
            continue
        changed.append('%s: %s -> %.3f mm' % (name, p.expression, val))
        plist.append(p)
        vlist.append(adsk.core.ValueInput.createByString('%.4f mm' % val))
    if not plist:
        return changed
    done = False
    if hasattr(design, 'modifyParameters'):
        try:
            done = design.modifyParameters(plist, vlist)
        except Exception:
            done = False
    if not done:
        for p, vi in zip(plist, vlist):
            p.expression = vi.stringValue
    adsk.doEvents()
    return changed


def export_parts(design, folder, step=True, stl=True, assembly=True):
    os.makedirs(folder, exist_ok=True)
    em = design.exportManager
    out = []
    for occ in design.rootComponent.occurrences:
        comp = occ.component
        if 'Referenz' in comp.name or comp.bRepBodies.count == 0:
            continue
        fname = comp.name.replace(' ', '_')
        was_on = occ.isLightBulbOn
        occ.isLightBulbOn = True
        try:
            if step:
                o = em.createSTEPExportOptions(os.path.join(folder, fname + '.step'), comp)
                em.execute(o)
                out.append(fname + '.step')
            if stl:
                bodies = [b for b in comp.bRepBodies if b.isSolid]
                for i, b in enumerate(bodies):
                    suf = '' if len(bodies) == 1 else '_%d' % (i + 1)
                    o = em.createSTLExportOptions(b, os.path.join(folder, fname + suf + '.stl'))
                    o.meshRefinement = adsk.fusion.MeshRefinementSettings.MeshRefinementHigh
                    em.execute(o)
                    out.append(fname + suf + '.stl')
        finally:
            occ.isLightBulbOn = was_on
    if assembly and step:
        o = em.createSTEPExportOptions(os.path.join(folder, 'Dermatoskop_Baugruppe.step'), design.rootComponent)
        em.execute(o)
        out.append('Dermatoskop_Baugruppe.step')
    return out


def default_folder(doc_name):
    stamp = datetime.datetime.now().strftime('%Y-%m-%d_%H%M')
    safe = ''.join(c if c.isalnum() or c in '-_' else '_' for c in doc_name)
    return os.path.join(os.path.expanduser('~/Desktop'), 'Dermatoskop_Export_%s_%s' % (safe, stamp))


# ---------------- Dialog ----------------

def read_inputs(inputs):
    v = {}
    for _, items in GROUPS:
        for iid, _, _, _ in items:
            ci = adsk.core.ValueCommandInput.cast(inputs.itemById(iid))
            if ci:
                v[iid] = ci.value * 10.0
    return v


def update_info(inputs, design):
    params, info, err = derive(read_inputs(inputs), design)
    txt = '<br>'.join(info)
    if err:
        txt += '<br><b>Achtung:</b> ' + '<br>'.join(err)
    box = adsk.core.TextBoxCommandInput.cast(inputs.itemById('info'))
    if box:
        box.formattedText = txt


class CreatedHandler(adsk.core.CommandCreatedEventHandler):
    def notify(self, args):
        try:
            design = adsk.fusion.Design.cast(app.activeProduct)
            cmd = args.command
            cmd.okButtonText = 'Anwenden'
            cmd.setDialogInitialSize(460, 720)
            inputs = cmd.commandInputs
            cur = current_values(design)
            inputs.addTextBoxCommandInput('doc', '', 'Modell: <b>%s</b> (wird nicht gespeichert)' % app.activeDocument.name, 1, True)
            for gi, (gname, items) in enumerate(GROUPS):
                present = [it for it in items if it[0] in cur]
                if not present:
                    continue
                g = inputs.addGroupCommandInput('grp%d' % gi, gname)
                g.isExpanded = gname.startswith('Akku')
                for iid, _, label, tip in present:
                    lab = label
                    if iid in LIMITS:
                        lab = '%s (%s bis %s)' % (label, fmt(LIMITS[iid][0]), fmt(LIMITS[iid][1]))
                    ci = g.children.addValueInput(iid, lab, 'mm', adsk.core.ValueInput.createByString('%.4g mm' % cur[iid]))
                    ci.tooltip = label
                    if tip:
                        ci.tooltipDescription = tip
            inputs.addTextBoxCommandInput('info', 'Berechnet', '', 5, True)
            ge = inputs.addGroupCommandInput('g_export', 'Export')
            ge.isExpanded = True
            ge.children.addBoolValueInput('exp_step', 'STEP je Teil + Baugruppe', True, '', False)
            ge.children.addBoolValueInput('exp_stl', 'STL je Teil', True, '', False)
            ge.children.addStringValueInput('exp_dir', 'Ordner', default_folder(app.activeDocument.name))
            update_info(inputs, design)
            for h, ev in ((ChangedHandler(), cmd.inputChanged), (ExecuteHandler(), cmd.execute),
                          (ValidateHandler(), cmd.validateInputs), (DestroyHandler(), cmd.destroy)):
                ev.add(h)
                handlers.append(h)
        except Exception:
            ui.messageBox('Fehler:\n' + traceback.format_exc())


class ChangedHandler(adsk.core.InputChangedEventHandler):
    def notify(self, args):
        try:
            update_info(args.inputs, adsk.fusion.Design.cast(app.activeProduct))
        except Exception:
            pass


class ValidateHandler(adsk.core.ValidateInputsEventHandler):
    def notify(self, args):
        try:
            inputs = args.inputs
            ok = all(adsk.core.ValueCommandInput.cast(inputs.itemById(i)).isValidExpression
                     for _, items in GROUPS for i, _, _, _ in items if inputs.itemById(i))
            if ok:
                _, _, err = derive(read_inputs(inputs), adsk.fusion.Design.cast(app.activeProduct))
                ok = not err
            args.areInputsValid = ok
        except Exception:
            args.areInputsValid = True


class ExecuteHandler(adsk.core.CommandEventHandler):
    def notify(self, args):
        try:
            design = adsk.fusion.Design.cast(app.activeProduct)
            inputs = args.command.commandInputs
            params, info, err = derive(read_inputs(inputs), design)
            if err:
                ui.messageBox('Nicht zulaessig, nichts geaendert:\n' + '\n'.join(err), 'Dermatoskop anpassen')
                return
            changed, probs, reverted = apply_checked(design, params)
            if reverted:
                ui.messageBox('Diese Kombination wuerde das Modell beschaedigen. Alle Werte wurden zurueckgesetzt.\n\n'
                              + '\n'.join(probs[:15]), 'Dermatoskop anpassen')
                return
            msg = []
            msg.append('Geaendert:\n' + ('\n'.join(changed) if changed else '(nichts)'))
            msg.append('\n'.join(info))
            msg.append('Pruefung: Modell fehlerfrei, keine Ueberschneidungen.')
            step = adsk.core.BoolValueCommandInput.cast(inputs.itemById('exp_step')).value
            stl = adsk.core.BoolValueCommandInput.cast(inputs.itemById('exp_stl')).value
            if step or stl:
                folder = os.path.expanduser(adsk.core.StringValueCommandInput.cast(inputs.itemById('exp_dir')).value)
                files = export_parts(design, folder, step, stl)
                msg.append('Export nach %s:\n%s' % (folder, '\n'.join(files)))
            msg.append('Dokument ist NICHT gespeichert. Rueckgaengig mit Cmd+Z.')
            ui.messageBox('\n\n'.join(msg), 'Dermatoskop anpassen')
        except Exception:
            ui.messageBox('Fehler:\n' + traceback.format_exc())


class DestroyHandler(adsk.core.CommandEventHandler):
    def notify(self, args):
        adsk.terminate()


def run(context):
    try:
        design = adsk.fusion.Design.cast(app.activeProduct)
        if not design or not design.userParameters.itemByName('Akku_D'):
            ui.messageBox('Bitte zuerst das parametrische Dermatoskop-Modell (v5) oeffnen und aktivieren.', 'Dermatoskop anpassen')
            return
        cd = ui.commandDefinitions.itemById(CMD_ID)
        if cd:
            cd.deleteMe()
        cd = ui.commandDefinitions.addButtonDefinition(CMD_ID, 'Dermatoskop anpassen', 'Masse eingeben, Modell neu aufbauen, exportieren')
        h = CreatedHandler()
        cd.commandCreated.add(h)
        handlers.append(h)
        cd.execute()
        adsk.autoTerminate(False)
    except Exception:
        ui.messageBox('Fehler:\n' + traceback.format_exc())


def stop(context):
    try:
        cd = ui.commandDefinitions.itemById(CMD_ID)
        if cd:
            cd.deleteMe()
    except Exception:
        pass
