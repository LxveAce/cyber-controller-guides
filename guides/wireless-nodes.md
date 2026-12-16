# Check a wireless node record

Version 2.1 is still in development. It adds an availability warning because 2.0.1 can make a saved record look like a working connection.

**Wireless nodes cannot be used yet.** You can manage records on your computer, but the app can't put a key into a node. The sketches in `firmware/node` use different keys, so messages don't get through even when **Provision** or **Attach locally** succeeds.

If you have a Quartermaster board, open **Scanner Nodes** instead. For a Meshtastic radio, use the [Meshtastic status and inbox](meshtastic.md) on the Mesh page.

## Find the right record

Open **Device > Mesh** and look for **Provisioned Nodes**. Read the availability message above the list. The app needs an unlocked access gate vault to show your records. If the vault is locked, the missing list tells you nothing about which IDs you've already used.

Check the **Node** number, **Label** and **Role** together. You supplied the label. Seeing it in the list doesn't mean a sensor has checked in. Keys stay out of the list.

## Make a local record

If you're keeping an inventory, check for a matching ID before adding a row. Enter an unused whole number from 0 to 65535. Choose the role, **host** or **node**, and add an optional label you can recognize later. Keep secrets out of it.

Click **Provision** and look for the new row. If the app reports an existing ID, check the old record first. Replacing its key won't fix a duplicate label or make the supplied firmware compatible.

## Understand the state before changing it

**Gateway** lists open gateway ports. If none is available, **Attach locally** stays disabled. When you attach a record to a gateway port, the app marks it **attached locally**. **Detach** disconnects the record from that port and keeps it in the list.

**Rotate** replaces the key. **Deprovision** removes the record and key from the vault. Both ask for a second click within four seconds. Leave the question alone to let it expire. Neither action repairs radio contact. If you were expecting live data, keep the record and check the availability message before changing anything else.

[Wireless node status](https://github.com/LxveAce/cyber-controller/blob/dev/src/core/nodes_controller.py) | [Mesh controls](https://github.com/LxveAce/cyber-controller/blob/dev/src/ui/web/static/views/device-mesh.js)
