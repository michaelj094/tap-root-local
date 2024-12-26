import { Dialog, DialogContent, DialogTitle, DialogTrigger } from "@/components/ui/dialog";
import { InfoIcon } from "lucide-react";

function EINInfoModal() {
    return (
        <Dialog>
            <DialogTrigger>
                <InfoIcon className="w-4 h-4 text-brand-blue" />
            </DialogTrigger>
            <DialogContent className="bg-white max-w-2xl">
                <DialogTitle className="text-2xl font-bold mb-4">Employer Identification Number (EIN)</DialogTitle>
                <h3 className="text-xl font-semibold">What is an EIN?</h3>
                <p>This is one way we verify nonprofit's eligibility.</p>
                <p>
                    EIN stands for Employer Identification Number (also known as the Federal Tax Identification
                    Number) which is a unique nine-digit number assigned by the Internal Revenue Service to business
                    entities operating in the United States for the purposes of identification.
                </p>
                <p>
                    We run EINs through an internal database to determine whether a charitable organization is
                    recognized as tax-exempt under Internal Revenue Code Section 501(c)3, as this is one of several
                    eligibility requirements for utilizing Taproot Plus.
                </p>
            </DialogContent>
        </Dialog>
    )
}

export default EINInfoModal;
