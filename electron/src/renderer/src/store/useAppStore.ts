/**
 * Copyright (c) codeofandrin
 *
 * This source code is licensed under the MIT license found in the
 * LICENSE file in the root directory of this source tree.
 */

import { create } from "zustand"

import { AppStatusType } from "../utils/enums"

interface AppStoreStatesType {
    status: AppStatusType
}

interface AppStoreActionsType {
    setStatus: (status: AppStatusType) => void
    reset: () => void
}

const initialStates: AppStoreStatesType = {
    status: AppStatusType.start
}

export const useAppStore = create<AppStoreStatesType & AppStoreActionsType>()((set) => ({
    ...initialStates,
    setStatus: (status) => set({ status: status }),
    reset: () => {
        set(initialStates)
    }
}))
