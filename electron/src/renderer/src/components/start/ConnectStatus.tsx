/**
 * Copyright (c) codeofandrin
 *
 * This source code is licensed under the MIT license found in the
 * LICENSE file in the root directory of this source tree.
 */

import { useState, useEffect } from "react"

import Button from "../common/Button"
import { EMail } from "../../utils/constants"
import * as api from "../../lib/api"
import { AppStatusType } from "../../utils/enums"
import { useAppStore } from "../../store/useAppStore"
import SVGSpinner from "../../assets/icons/Spinner.svg?react"
import SVGX from "../../assets/icons/X.svg?react"

async function connect(setIsError: Function, setStatus: Function) {
  const { isError } = await api.checkHealth()
  if (isError) {
    setIsError(true)
  } else {
    setIsError(false)
    setStatus(AppStatusType.main)
  }
}

interface ErrorPropsType {
  retry: Function
}

function Error({ retry }: ErrorPropsType) {
  function handleContactSupport() {
    window.open(`mailto:${EMail.help}`, "_blank")
  }

  function handleTryAgain() {
    retry()
  }

  return (
    <div className="flex flex-col items-center">
      <div className="flex items-center">
        <p className="text-neutral-500">Starting exifoo failed.</p>
        <SVGX className="ml-3 h-6 w-6 text-red-600" />
      </div>
      <p className="mt-4 text-center text-xs text-neutral-400">
        Please try again. If the issue persists, please contact support.
      </p>
      <div className="mt-14 flex items-center justify-between">
        <Button className="w-36" size="sm-xs" color="accent" onClick={handleContactSupport}>
          Contact Support
        </Button>
        <Button className="ml-5 w-36" size="sm-xs" color="primary" onClick={handleTryAgain}>
          Try again
        </Button>
      </div>
    </div>
  )
}

function Loading() {
  return (
    <>
      <p className="text-neutral-500">Starting...</p>
      <SVGSpinner className="ml-3 h-4.5 w-4.5 animate-spin fill-neutral-500 text-neutral-300" />
    </>
  )
}

export default function ConnectStatus() {
  const [isError, setIsError] = useState(false)
  const { setStatus } = useAppStore()

  // on mount
  useEffect(() => {
    setTimeout(async () => {
      await connect(setIsError, setStatus)
    }, 6000)
  }, [])

  function retry() {
    setIsError(false)
    setTimeout(async () => {
      await connect(setIsError, setStatus)
    }, 500)
  }

  let stateElem = <Loading />
  if (isError) {
    stateElem = <Error retry={retry} />
  }

  return (
    <div className="h-1/2 justify-end">
      <div className="mt-10 flex justify-center">
        <div className="flex max-w-sm items-center motion-translate-x-in-[-5%] motion-blur-in-[10px] motion-opacity-in-0 motion-duration-200 motion-delay-[5500ms]">
          {stateElem}
        </div>
      </div>
    </div>
  )
}
