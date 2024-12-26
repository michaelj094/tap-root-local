import { UploadButton } from "@bytescale/upload-widget-react";
import * as Bytescale from "@bytescale/sdk";
import { useState, useEffect } from "react"

const options = {
    apiKey: "public_FW25cG4CWUpnBnFY9sEGxSJNeJvQ",
    maxFileCount: 1
};

function ProfileUploader() {
    const emptyImage = document.getElementById("uploader")?.getAttribute("data-empty-image")
    const organizationId = document.getElementById("uploader")?.getAttribute("data-organization-id")
    const [image, setImage] = useState<string | null>(null)

    useEffect(() => {
        fetch(`/profile/uploadcare?organization_id=${organizationId ?? ""}`)
            .then((res) => res.json())
            .then((data) => {
                if (data.cdnUrl) {
                    const url = Bytescale.UrlBuilder.url({
                        accountId: "FW25cG4",
                        filePath: data.cdnUrl,
                        options: {
                            transformation: 'preset',
                            transformationPreset: 'thumbnail-square'
                        }
                    })

                    setImage(url)
                }
            })
    }, [])

    return (
        <div className="text-center">
            {image && <img src={`${image}`} alt="Profile" className="mb-8 mx-auto max-w-[240px] rounded-lg" />}
            {!image && <img src={`${emptyImage}`} alt="" className="mb-8 mx-auto max-w-[240px]" />}

            <UploadButton options={options}
                onComplete={files => {
                    if (files.length > 0) {
                        const url = Bytescale.UrlBuilder.url({
                            accountId: "FW25cG4",
                            filePath: files[0].filePath,
                            options: {
                                transformation: 'preset',
                                transformationPreset: 'thumbnail-square'
                            }
                        })

                        setImage(url)
                        fetch("/profile/uploadcare", {
                            method: "POST",
                            body: JSON.stringify({ cdn: files[0].filePath, organization_id: organizationId ?? "" }),
                        })
                    }
                }}>
                {({ onClick }) =>
                    <button onClick={onClick}>
                        Upload a file...
                    </button>
                }
            </UploadButton>
        </div>
    )
}

export default ProfileUploader