DefinitionBlock("", "SSDT", 1, "AMLTST", "OBJ_TYPE", 1)
{
    Scope (_SB)
    {
        Device (TEST)
        {
            Name (_HID, "PNP0A05")

            OperationRegion (TREG, 0xFF, 0, 1)
            Field (TREG)
            {
                DUMY, 8
            }

            Event (TEVT)

            Mutex (TMTX)

            PowerResource (TPWR, 0, 0)
            {
                Name (STAT, 1)

                Function (_STA, IntObj)
                {
                    Return (STAT)
                }

                Function (_ON)
                {
                    STAT = 1
                }

                Function (_OFF)
                {
                    STAT = 0
                }
            }

            ThermalZone (TTHM)
            {
                Function (_TMP, IntObj)
                {
                    Return (3032)
                }

                Function (_CRT, IntObj)
                {
                    Return (3632)
                }
            }

            Name (TBUF, Buffer (1) { 0 })
            CreateByteField (TBUF, 0, TFLD)

            // Uninitialized
            Function (TD00, IntObj)
            {
                Return (ObjectType (Local0))
            }

            // Integer
            Function (TD01, IntObj)
            {
                Local0 = 1

                Return (ObjectType (Local0))
            }

            // String
            Function (TD02, IntObj)
            {
                Local0 = ""

                Return (ObjectType (Local0))
            }

            // Buffer
            Function (TD03, IntObj)
            {
                Local0 = Buffer (1) { }

                Return (ObjectType (Local0))
            }

            // Package
            Function (TD04, IntObj)
            {
                Local0 = Package (1) { }

                Return (ObjectType (Local0))
            }

            // Field Unit
            Function (TD05, IntObj)
            {
                Return (ObjectType (DUMY))
            }

            // Device
            Function (TD06, IntObj)
            {
                Return (ObjectType (TEST))
            }

            // Event
            Function (TD07, IntObj)
            {
                Return (ObjectType (TEVT))
            }

            // Method
            Function (TD08, IntObj)
            {
                Return (ObjectType (TD08))
            }

            // Mutex
            Function (TD09, IntObj)
            {
                Return (ObjectType (TMTX))
            }

            // Operation Region
            Function (TD0A, IntObj)
            {
                Return (ObjectType (TREG))
            }

            // Power Resource
            Function (TD0B, IntObj)
            {
                Return (ObjectType (TPWR))
            }

            // Thermal Zone
            Function (TD0D, IntObj)
            {
                Return (ObjectType (TTHM))
            }

            // Buffer Field
            Function (TD0E, IntObj)
            {
                Return (ObjectType (TFLD))
            }

            // Debug Object
            Function (TD10, IntObj)
            {
                Return (ObjectType (Debug))
            }

            // Scope
            Function (TD11, IntObj)
            {
                Return (ObjectType (_SB))
            }

            // Uninitialized Reference
            Function (TR00, IntObj)
            {
                Return (ObjectType (RefOf (Local0)))
            }

            // Integer Reference
            Function (TR01, IntObj)
            {
                Local0 = 1

                Return (ObjectType (RefOf (Local0)))
            }

            // String Reference
            Function (TR02, IntObj)
            {
                Local0 = ""

                Return (ObjectType (RefOf (Local0)))
            }

            // Buffer Reference
            Function (TR03, IntObj)
            {
                Local0 = Buffer (1) { }

                Return (ObjectType (RefOf (Local0)))
            }

            // Package Reference
            Function (TR04, IntObj)
            {
                Local0 = Package (1) { }

                Return (ObjectType (RefOf (Local0)))
            }

            // Field Unit Reference
            Function (TR05, IntObj)
            {
                Return (ObjectType (RefOf (DUMY)))
            }

            // Device Reference
            Function (TR06, IntObj)
            {
                Return (ObjectType (RefOf (TEST)))
            }

            // Event Reference
            Function (TR07, IntObj)
            {
                Return (ObjectType (RefOf (TEVT)))
            }

            // Method Reference
            Function (TR08, IntObj)
            {
                Return (ObjectType (RefOf (TD08)))
            }

            // Mutex Reference
            Function (TR09, IntObj)
            {
                Return (ObjectType (RefOf (TMTX)))
            }

            // Operation Region Reference
            Function (TR0A, IntObj)
            {
                Return (ObjectType (RefOf (TREG)))
            }

            // Power Resource Reference
            Function (TR0B, IntObj)
            {
                Return (ObjectType (RefOf (TPWR)))
            }

            // Thermal Zone Reference
            Function (TR0D, IntObj)
            {
                Return (ObjectType (RefOf (TTHM)))
            }

            // Buffer Field Reference
            Function (TR0E, IntObj)
            {
                Return (ObjectType (RefOf (TFLD)))
            }

            // Debug Object Reference
            Function (TR10, IntObj)
            {
                Return (ObjectType (RefOf (Debug)))
            }

            // Scope Reference
            Function (TR11, IntObj)
            {
                Return (ObjectType (RefOf (_SB)))
            }
        }
    }
}