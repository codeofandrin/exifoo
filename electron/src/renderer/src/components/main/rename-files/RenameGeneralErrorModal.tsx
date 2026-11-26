/**
 * Copyright (c) codeofandrin
 *
 * This source code is licensed under the MIT license found in the
 * LICENSE file in the root directory of this source tree.
 */

import { Modal } from "flowbite-react"

import Button from "../../common/Button"
import ExternalLink from "../../common/ExternalLink"
import { EMail } from "../../../utils/constants"
import SVGX from "../../../assets/icons/X.svg?react"
import SVGHelpCircle from "../../../assets/icons/HelpCircle.svg?react"

const modalTheme = {
  root: {
    sizes: {
      sm: "max-w-[470px] max-h-[360px]"
    },
    show: {
      on: "flex bg-gray-900 bg-opacity-40"
    }
  }
}

interface RenameGeneralErrorModalPropsType {
  isOpen: boolean
  close: Function
}

export default function RenameGeneralErrorModal({ isOpen, close }: RenameGeneralErrorModalPropsType) {
  function handleClose() {
    close()
  }

  return (
    <Modal show={isOpen} onClose={handleClose} theme={modalTheme} size="sm">
      <Modal.Body>
        {/* Icon */}
        <div className="w-fit">
          <div className="rounded-full bg-red-100/50 p-2">
            <div className="rounded-full bg-red-200/50 p-2">
              <SVGX className="w-6 text-red-500" />
            </div>
          </div>
        </div>
        {/* Title */}
        <h1 className="neutral-800 mt-3 text-lg font-semibold">Something went wrong</h1>
        {/* Description */}
        <div className="mt-2 text-sm text-neutral-500">
          <p>Renaming files failed.</p>
          <p>Something went wrong unexpectedly. Please try again.</p>
        </div>
      </Modal.Body>
      <Modal.Footer className="justify-between">
        <div className="mt-auto items-end">
          <ExternalLink href={`mailto:${EMail.help}`} color="silent">
            <SVGHelpCircle className="w-4 stroke-2 text-neutral-500 transition-colors duration-200 hover:text-neutral-700" />
          </ExternalLink>
        </div>
        <Button className="w-32" onClick={handleClose} color="accent" size="sm">
          Close
        </Button>
      </Modal.Footer>
    </Modal>
  )
}
