##############################################################################
#
#  PROJEKT:   GeoListe 1.1 fuer FreeGEOS
#  DATEI:     gliste.gp  -  Geode-Parameter fuer den GLUE-Linker
#
##############################################################################

name     gliste.app
longname "GeoListe"

# Kennung GLST mit eigener Hersteller-ID 16506 (Programm und Icon)
tokenchars "GLST"
tokenid    16506

type   appl, process, single
class  LProcessClass
appobj LApp

heapspace 6000
stack     6000

library geos
library ui
library ansic
library text
library spool

resource AppResource  ui-object
resource Interface    ui-object
resource MenuUI       ui-object
resource DialogUI     ui-object
resource PrintUI      ui-object
# Die Dokumentgruppe laeuft im Prozess-Thread
resource DocGroupUI   object
resource ICONRESOURCE lmem read-only shared
resource StringsUI    lmem read-only shared
resource TemplateUI   lmem read-only shared
resource DataCode     code read-only shared
resource TextCode     code read-only shared
resource DrawCode     code read-only shared
resource PrintCode    code read-only shared
resource LogicCode    code read-only shared
resource EditCode     code read-only shared
resource DialogCode   code read-only shared
